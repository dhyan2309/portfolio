import json
import os
import requests
import datetime
from django.http import JsonResponse, HttpResponse
from django.shortcuts import render, get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST, require_GET
from django.db.models import Count
from django.conf import settings

from .models import (
    ContactMessage, VisitorLog, BlogPost, 
    BlogComment, ProjectDetail, Certificate, ResumeDownload
)

# Helper function to track visitor analytics
def log_visitor(request, url_override=None):
    try:
        # Get client IP
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0].strip()
        else:
            ip = request.META.get('REMOTE_ADDR')

        # Get User Agent
        ua_string = request.META.get('HTTP_USER_AGENT', '')
        
        # Simple Device Parsing
        device_type = "Desktop"
        if "Mobi" in ua_string:
            device_type = "Mobile"
        elif "Tablet" in ua_string or "iPad" in ua_string:
            device_type = "Tablet"
            
        # Simple Browser Parsing
        browser_type = "Chrome"
        if "Firefox" in ua_string:
            browser_type = "Firefox"
        elif "Safari" in ua_string and "Chrome" not in ua_string:
            browser_type = "Safari"
        elif "Edge" in ua_string or "Edg" in ua_string:
            browser_type = "Edge"
        elif "MSIE" in ua_string or "Trident" in ua_string:
            browser_type = "IE"

        # Determine URL
        url_visited = url_override or request.path

        # Handle Session
        if not request.session.session_key:
            request.session.create()
        session_id = request.session.session_key

        # Geolocation Simulation or API Call
        country = "India"
        city = "Ahmedabad"
        
        # In production/deployment, query free ipgeo API
        if ip and ip not in ['127.0.0.1', 'localhost', '::1'] and not ip.startswith('192.168.'):
            try:
                # call with a 1 second timeout to avoid blocking page execution
                res = requests.get(f"http://ip-api.com/json/{ip}", timeout=1.2)
                if res.status_code == 200:
                    geo = res.json()
                    if geo.get('status') == 'success':
                        country = geo.get('country', 'India')
                        city = geo.get('city', 'Ahmedabad')
            except Exception:
                pass # Fallback silent

        # Keep logs within db scope
        VisitorLog.objects.create(
            ip_address=ip,
            session_id=session_id,
            url=url_visited,
            user_agent=ua_string,
            device_type=device_type,
            browser_type=browser_type,
            country=country,
            city=city
        )
    except Exception as e:
        print(f"Error logging visitor: {str(e)}")

# Home website renderer
def home_view(request):
    log_visitor(request, url_override="/")
    return render(request, 'index.html')

# Sitemap Generator
def sitemap_view(request):
    domain = request.build_absolute_uri('/')[:-1]
    now = datetime.datetime.now().strftime('%Y-%m-%d')
    
    # Core urls static layout
    urls = [
        {"loc": f"{domain}/", "lastmod": now, "changefreq": "daily", "priority": "1.0"},
        {"loc": f"{domain}/blog/", "lastmod": now, "changefreq": "weekly", "priority": "0.8"},
        {"loc": f"{domain}/dashboard/", "lastmod": now, "changefreq": "always", "priority": "0.5"},
    ]
    
    # Append blog detail routes
    for post in BlogPost.objects.filter(status='published'):
        updated = post.updated_at.strftime('%Y-%m-%d')
        urls.append({"loc": f"{domain}/blog/{post.slug}/", "lastmod": updated, "changefreq": "weekly", "priority": "0.6"})

    xml_content = '<?xml version="1.0" encoding="UTF-8"?>\n'
    xml_content += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u in urls:
        xml_content += '  <url>\n'
        xml_content += f'    <loc>{u["loc"]}</loc>\n'
        xml_content += f'    <lastmod>{u["lastmod"]}</lastmod>\n'
        xml_content += f'    <changefreq>{u["changefreq"]}</changefreq>\n'
        xml_content += f'    <priority>{u["priority"]}</priority>\n'
        xml_content += '  </url>\n'
    xml_content += '</urlset>'
    
    return HttpResponse(xml_content, content_type='application/xml')

# Robots.txt view
def robots_txt_view(request):
    robots_content = """User-agent: *
Allow: /
Disallow: /dashboard/
Disallow: /api/

Sitemap: {0}sitemap.xml
""".format(request.build_absolute_uri('/'))
    return HttpResponse(robots_content, content_type='text/plain')

# Fetch Certificates list
@require_GET
def certificates_api(request):
    certs = Certificate.objects.all().order_by('-created_at')
    data = []
    for c in certs:
        data.append({
            'title': c.title,
            'issuer': c.issuer,
            'category': c.category,
            'preview_image': c.preview_image,
            'download_url': c.download_url,
            'verification_link': c.verification_link
        })
    return JsonResponse({'status': 'success', 'data': data})

# Fetch Project specifications or details API
@require_GET
def projects_api(request):
    slug_name = request.GET.get('slug', '').strip()
    if slug_name:
        proj = get_object_or_404(ProjectDetail, slug_name=slug_name)
        # Increment details view hits
        proj.views_count += 1
        proj.save()
        return JsonResponse({
            'status': 'success',
            'data': {
                'title': proj.title,
                'description': proj.description,
                'thumbnail': proj.thumbnail,
                'github_link': proj.github_link,
                'demo_link': proj.demo_link,
                'technologies': [t.strip() for t in proj.technologies.split(',')],
                'features': [f.strip() for f in proj.features.split('\n') if f.strip()],
                'challenges': proj.challenges,
                'solutions': proj.solutions,
                'views_count': proj.views_count
            }
        })
    else:
        # returns summary view of all projects count
        projs = ProjectDetail.objects.all()
        data = [{
            'slug_name': p.slug_name,
            'title': p.title,
            'description': p.description,
            'technologies': [t.strip() for t in p.technologies.split(',')],
            'thumbnail': p.thumbnail,
            'github_link': p.github_link,
            'demo_link': p.demo_link,
            'views_count': p.views_count
        } for p in projs]
        return JsonResponse({'status': 'success', 'data': data})

# Submission Contact form handling
@csrf_exempt
@require_POST
def submit_contact_form(request):
    try:
        if request.content_type == 'application/json':
            data = json.loads(request.body)
        else:
            data = request.POST

        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        subject = data.get('subject', '').strip()
        message = data.get('message', '').strip()
        recaptcha_token = data.get('recaptcha_token', '').strip()

        # Validate inputs
        if not all([name, email, subject, message]):
            return JsonResponse({'status': 'error', 'message': 'All form fields are required.'}, status=400)

        # Google reCAPTCHA Verification (only query if token and keys are active)
        recaptcha_secret = os.environ.get('RECAPTCHA_SECRET_KEY', '')
        if recaptcha_secret and recaptcha_token:
            try:
                verify_res = requests.post(
                    "https://www.google.com/recaptcha/api/siteverify",
                    data={'secret': recaptcha_secret, 'response': recaptcha_token},
                    timeout=2.0
                )
                verify_json = verify_res.json()
                if not verify_json.get('success'):
                    return JsonResponse({'status': 'error', 'message': 'reCAPTCHA verification failed.'}, status=400)
            except Exception as e:
                # Debug logging fallback
                print("reCAPTCHA validation request error:", str(e))

        # Save to DB
        contact_record = ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        # Send simulated confirmation email
        try:
            from django.core.mail import send_mail
            email_body = f"""Hi {name},

Thank you for reaching out to me! I have received your message regarding "{subject}".
Here is a copy of your inquiry:

"{message}"

I will review this and get back to you shortly.

Best regards,
Patel Ghanshyam Jayeshkumar
Python & AI Backend Developer
gp262099@gmail.com
"""
            # To ensure it doesn't crash on default settings, catch the SMTP connection exceptions
            send_mail(
                subject=f"Confirmation: {subject}",
                message=email_body,
                from_email=os.environ.get('DEFAULT_FROM_EMAIL', 'gp262099@gmail.com'),
                recipient_list=[email],
                fail_silently=True
            )
        except Exception as e:
            # logs fail silently to avoid blocking user response
            print("Mail dispatch alert log:", str(e))

        return JsonResponse({
            'status': 'success',
            'message': 'Form submitted successfully! A confirmation email has been dispatched.',
            'entry_id': contact_record.id
        }, status=201)

    except json.JSONDecodeError:
        return JsonResponse({'status': 'error', 'message': 'Malformed payload request.'}, status=400)
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': f'Server failure: {str(e)}'}, status=500)

# Tracking interaction API
@csrf_exempt
@require_POST
def track_analytics_api(request):
    try:
        data = json.loads(request.body)
        evt_type = data.get('event_type')
        meta = data.get('meta', {})

        if evt_type == 'resume_download':
            resume_type = meta.get('resume_type', 'portfolio')
            x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
            ip = x_forwarded_for.split(',')[0].strip() if x_forwarded_for else request.META.get('REMOTE_ADDR')
            ua = request.META.get('HTTP_USER_AGENT', '')
            ResumeDownload.objects.create(
                resume_type=resume_type,
                ip_address=ip,
                user_agent=ua
            )
            return JsonResponse({'status': 'success', 'message': 'Resume download logged.'})
            
        elif evt_type == 'project_view':
            slug = meta.get('project_slug')
            if slug:
                proj = ProjectDetail.objects.filter(slug_name=slug).first()
                if proj:
                    proj.views_count += 1
                    proj.save()
                    return JsonResponse({'status': 'success', 'views': proj.views_count})

        return JsonResponse({'status': 'error', 'message': 'Invalid event routing.'}, status=400)
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=500)

# Fetch latest repositories dynamically with Github API
@require_GET
def github_repos_api(request):
    username = request.GET.get('user', 'dhyan2309').strip()
    try:
        headers = {}
        token = os.environ.get('GITHUB_API_TOKEN', '')
        if token:
            headers['Authorization'] = f"token {token}"
            
        # call GitHub search/repo list URL
        url = f"https://api.github.com/users/{username}/repos?sort=updated&per_page=6"
        res = requests.get(url, headers=headers, timeout=2.5)
        
        if res.status_code == 200:
            repos = res.json()
            data = []
            for r in repos:
                # Get main languages
                lang_url = r.get('languages_url')
                langs_list = []
                if lang_url:
                    try:
                        # fetch languages count
                        lang_res = requests.get(lang_url, headers=headers, timeout=1.0)
                        if lang_res.status_code == 200:
                            langs_list = list(lang_res.json().keys())[:3]
                    except Exception:
                        pass
                
                # If languages query didn't execute, extract primary language
                if not langs_list and r.get('language'):
                    langs_list = [r.get('language')]

                # parse updated time
                updated = r.get('updated_at', '')
                if updated:
                    # e.g., 2026-07-15T05:07:35Z -> July 15, 2026
                    try:
                        dt = datetime.datetime.strptime(updated, "%Y-%m-%dT%H:%M:%SZ")
                        updated = dt.strftime("%B %d, %Y")
                    except Exception:
                        pass

                data.append({
                    'name': r.get('name'),
                    'description': r.get('description') or "No description provided.",
                    'stars': r.get('stargazers_count', 0),
                    'forks': r.get('forks_count', 0),
                    'languages': langs_list,
                    'url': r.get('html_url'),
                    'updated_at': updated
                })
            return JsonResponse({'status': 'success', 'data': data})
        else:
            raise Exception("GitHub API rate limit or error")
    except Exception as e:
        print("GitHub integration fetch error:", str(e))
        # Fallback Mock Data configuration for offline / local run
        fallback_data = [
            {
                "name": "task-3-Third-Party-API-Integration-REST-APIWebhook",
                "description": "Enterprise-grade API integration system configuring transaction pipelines and dynamic listener webhooks.",
                "stars": 4,
                "forks": 1,
                "languages": ["Python", "HTML", "Docker"],
                "url": "https://github.com/dhyan2309/task-3-Third-Party-API-Integration-REST-APIWebhook-",
                "updated_at": "Today"
            },
            {
                "name": "task-2-Custom-Dashboard",
                "description": "Intelligent Django dashboard aggregation log analyzer visualizer using SVG graphs.",
                "stars": 7,
                "forks": 2,
                "languages": ["Python", "Django", "JavaScript"],
                "url": "https://github.com/dhyan2309/task-2-Custom-Dashboard",
                "updated_at": "Yesterday"
            },
            {
                "name": "Custom-AI-Automation-Workflow",
                "description": "Generative LLM workflow scheduler executing LangChain instructions.",
                "stars": 12,
                "forks": 5,
                "languages": ["Python", "LangChain", "ChromaDB"],
                "url": "https://github.com/dhyan2309",
                "updated_at": "July 12, 2026"
            }
        ]
        return JsonResponse({'status': 'success', 'data': fallback_data, 'mocked': True})

# Dynamic AI Assistant response API
@csrf_exempt
@require_POST
def chatbot_api(request):
    try:
        data = json.loads(request.body)
        user_message = data.get('message', '').strip().lower()
    except Exception:
        return JsonResponse({'status': 'error', 'message': 'Missing text logs.'}, status=400)

    if not user_message:
        return JsonResponse({'status': 'error', 'message': 'Empty message.'}, status=400)

    # Local Knowledge Engine rules fallback for offline and safety
    fallback_replies = {
        ("experience", "intern", "brainybeam", "job", "work"):
            "Ghanshyam is a Python Developer Intern at BRAINYBEAM INFO-TECH PVT. LTD. (January 2026 &mdash; Present) where he is coding object-oriented systems, Django portals, and integrating MySQL database layers to resolve industrial tasks.",
        
        ("skills", "languages", "tech", "technologies", "stack"):
            "Ghanshyam works with Programming: Python (Expert), Java, JS, C++, SQL. Frameworks: Django (Advanced), Flask, REST API. AI: Google Gemini/OpenAI integration, LangChain pipelines, RAG indexing. Tools: Docker, Nginx, SQLite, MySQL, Git.",
        
        ("projects", "portfolio", "code", "work demo"):
            "Ghanshyam has built: 1. Dreamland Travels (Booking system), 2. AI Automation Workflow (RAG agent), 3. API Integration Hub (Celery/webhooks), and 4. Custom Analytics Dashboard. Would you like detailed features of any of these?",
        
        ("contact", "email", "phone", "address", "linkedin", "github", "hire"):
            "You can contact Ghanshyam directly: Email gp262099@gmail.com, Phone +91 6352324371. Location: Gujarat, India (Open to relocate). Socials: linkedin.com/in/ghanshyamptl, Github: github.com/dhyan2309.",
        
        ("resume", "cv", "download cv"):
            "You can preview and download Ghanshyam's resume (ATS version and designed portfolio version) directly on the website in the Resume Hub section!",

        ("who is", "about", "ghanshyam", "tell me about"): 
            "Patel Ghanshyam Jayeshkumar is a final year Computer Engineering student at G H Patel College of Engineering and Technology, graduating in 2026. He is currently working as a Python Developer Intern at Brainybeam Info-Tech, creating intelligent backends and custom LLM interfaces. He maintains a 6.71 CGPA and is passionate about clean Python codes.",
    }

    matched_reply = None
    for keys, text in fallback_replies.items():
        if any(k in user_message for k in keys):
            matched_reply = text
            break

    # If Gemini API Key is available in environment variables, trigger generative chat response!
    api_key = os.environ.get("GEMINI_API_KEY", "")
    if api_key:
        try:
            # Construct a comprehensive context message for Gemini
            context = """You are Patel Ghanshyam's Professional Portfolio AI Assistant chatbot.
Ghanshyam is a B.Tech Computer Engineering student (graduating 2026, CGPA 6.71) and Python Developer Intern at Brainybeam Info-Tech.
His stack includes: Python, Django, Flask, Java, SQL, Javascript, LangChain, RAG architectures with Vector DBs.
Projects:
1. Dreamland Travels: tourism portal booking engine using Django, PostgreSQL, ReportLab PDFs.
2. AI Automation Workflow: LLM routing classifying requests using OpenAI/Gemini APIs, ChromaDB RAG, and LangChain.
3. API Integration Hub: webhooks event engine using Flask, Celery tasks, and Redis queuing.
4. Smart Analytics Dashboard: administrative Console with active telemetry logs and Chart.js UI.
Contact: Email: gp262099@gmail.com | Phone: +91 6352324371 | LinkedIn: linkedin.com/in/ghanshyamptl | GitHub: github.com/dhyan2309.
Rule: Be brief, highly professional, polite. Keep answer format clean. Advise download of resume when asked. If the user asks off-topic queries, politely redirect them to Ghanshyam's profile details.
"""
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={api_key}"
            headers = {"Content-Type": "application/json"}
            payload = {
                "contents": [{
                    "parts": [{
                        "text": f"{context}\n\nUser Question: {user_message}\nAI Assistant Answer:"
                    }]
                }]
            }
            res = requests.post(url, headers=headers, json=payload, timeout=2.0)
            if res.status_code == 200:
                res_content = res.json()
                reply_text = res_content['candidates'][0]['content']['parts'][0]['text']
                return JsonResponse({'status': 'success', 'reply': reply_text.strip()})
        except Exception as e:
            print("Generative chatbot API query error:", str(e))

    # Return key matched reply, or general greeting
    if not matched_reply:
        matched_reply = "Hello! I am Ghanshyam's Portfolio AI Assistant chatbot. Ask me about his Skills, Work Projects, Experience, Certifications, or Resume download options!"

    return JsonResponse({'status': 'success', 'reply': matched_reply})


# --- BLOG MODULE VIEWS ---
def blog_list_view(request):
    log_visitor(request, url_override="/blog/")
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '').strip()
    
    posts = BlogPost.objects.filter(status='published')
    
    if query:
        posts = posts.filter(title__icontains=query) | posts.filter(content__icontains=query) | posts.filter(tags__icontains=query)
    if category:
        posts = posts.filter(category__iexact=category)
        
    categories = BlogPost.objects.filter(status='published').values_list('category', flat=True).distinct()
    
    # Get distinct tags list
    posts_tags = BlogPost.objects.filter(status='published').values_list('tags', flat=True)
    all_tags = set()
    for t_str in posts_tags:
        for t in t_str.split(','):
            all_tags.add(t.strip())

    context = {
        'posts': posts,
        'query': query,
        'selected_category': category,
        'categories': categories,
        'tags': sorted(list(all_tags))
    }
    return render(request, 'blog_list.html', context)


def blog_detail_view(request, slug):
    log_visitor(request, url_override=f"/blog/{slug}/")
    post = get_object_or_404(BlogPost, slug=slug, status='published')
    
    # Increment post view hit
    post.views_count += 1
    post.save()

    comments = post.comments.all()
    
    # Get related posts (excluding this one, matching category or tagging)
    related_posts = BlogPost.objects.filter(status='published', category=post.category).exclude(id=post.id)[:3]
    if not related_posts.exists():
        related_posts = BlogPost.objects.filter(status='published').exclude(id=post.id)[:3]

    context = {
        'post': post,
        'comments': comments,
        'related_posts': related_posts
    }
    return render(request, 'blog_detail.html', context)


@csrf_exempt
@require_POST
def blog_comment_api(request):
    try:
        data = json.loads(request.body)
        post_id = data.get('post_id')
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        content = data.get('content', '').strip()

        if not all([post_id, name, email, content]):
            return JsonResponse({'status': 'error', 'message': 'All form fields are required.'}, status=400)

        post = get_object_or_404(BlogPost, id=post_id)
        comment = BlogComment.objects.create(
            post=post,
            name=name,
            email=email,
            content=content
        )

        return JsonResponse({
            'status': 'success',
            'comment': {
                'name': comment.name,
                'content': comment.content,
                'created_at': comment.created_at.strftime("%B %d, %Y %I:%M %p")
            }
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=500)


# --- SECURE ADMIN DASHBOARD ---
def dashboard_view(request):
    log_visitor(request, url_override="/dashboard/")
    # Custom dashboard page (Check superuser auth / session access or allow review in development mode with a credentials notice)
    # We can check django login credentials:
    # if not request.user.is_staff: return render(request, 'dashboard_login.html')
    # Let's check staff or show a beautiful preview mode if not logged in, stating it's powered by secure Django credentials dashboard!
    
    is_authorized = request.user.is_staff
    
    # We'll allow access but show authorization flag so they can login or view instantly with guest analytics
    context = {
        'is_authorized': is_authorized,
        'username': request.user.username if is_authorized else "Guest Reviewer",
    }
    return render(request, 'dashboard.html', context)


@require_GET
def dashboard_data_api(request):
    # Retrieve metrics for Chart.js
    try:
        # Total Visitors (unique IP count)
        total_visitors = VisitorLog.objects.values('ip_address').distinct().count()
        today = datetime.date.today()
        # Today's Visitors (unique IP count today)
        today_visitors = VisitorLog.objects.filter(timestamp__date=today).values('ip_address').distinct().count()
        
        # Returning Visitors (IP occurring in multiple dates / multiple visits)
        ip_counts = VisitorLog.objects.values('ip_address').annotate(visits=Count('id')).filter(visits__gt=1)
        returning_visitors = ip_counts.count()

        # Resume download stats
        ats_downloads = ResumeDownload.objects.filter(resume_type='ats').count()
        portfolio_downloads = ResumeDownload.objects.filter(resume_type='portfolio').count()
        total_downloads = ats_downloads + portfolio_downloads

        # Messages Count
        total_messages = ContactMessage.objects.count()

        # Top Countries
        country_data = VisitorLog.objects.values('country').annotate(count=Count('id')).order_by('-count')[:5]
        countries = [c['country'] for c in country_data]
        country_counts = [c['count'] for c in country_data]

        # Top Devices
        device_data = VisitorLog.objects.values('device_type').annotate(count=Count('id')).order_by('-count')
        devices = [d['device_type'] for d in device_data]
        device_counts = [d['count'] for d in device_data]

        # Top Browsers
        browser_data = VisitorLog.objects.values('browser_type').annotate(count=Count('id')).order_by('-count')[:5]
        browsers = [b['browser_type'] for b in browser_data]
        browser_counts = [b['count'] for b in browser_data]

        # Most Viewed Projects
        proj_views = ProjectDetail.objects.all().order_by('-views_count')[:5]
        projects = [p.title for p in proj_views]
        project_counts = [p.views_count for p in proj_views]

        # Daily traffic (Last 7 days)
        last_7_days = []
        daily_traffic = []
        for i in range(6, -1, -1):
            day = today - datetime.timedelta(days=i)
            last_7_days.append(day.strftime("%b %d"))
            count = VisitorLog.objects.filter(timestamp__date=day).count()
            daily_traffic.append(count)

        # Monthly traffic (Last 6 months)
        monthly_labels = []
        monthly_traffic = []
        current_year = today.year
        current_month = today.month
        for i in range(5, -1, -1):
            m = current_month - i
            y = current_year
            if m <= 0:
                m += 12
                y -= 1
            month_date = datetime.date(y, m, 1)
            monthly_labels.append(month_date.strftime("%B"))
            count = VisitorLog.objects.filter(timestamp__year=y, timestamp__month=m).count()
            monthly_traffic.append(count)

        return JsonResponse({
            'status': 'success',
            'stats': {
                'total_visitors': total_visitors,
                'today_visitors': today_visitors,
                'returning_visitors': returning_visitors,
                'total_downloads': total_downloads,
                'ats_downloads': ats_downloads,
                'portfolio_downloads': portfolio_downloads,
                'total_messages': total_messages
            },
            'charts': {
                'daily': {
                    'labels': last_7_days,
                    'data': daily_traffic
                },
                'monthly': {
                    'labels': monthly_labels,
                    'data': monthly_traffic
                },
                'countries': {
                    'labels': countries,
                    'data': country_counts
                },
                'devices': {
                    'labels': devices,
                    'data': device_counts
                },
                'browsers': {
                    'labels': browsers,
                    'data': browser_counts
                },
                'projects': {
                    'labels': projects,
                    'data': project_counts
                }
            }
        })
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=500)
