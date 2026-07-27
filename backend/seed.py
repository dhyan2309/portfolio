import os
import django
import random
from datetime import datetime, timedelta


os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from portfolio_api.models import ContactMessage, VisitorLog, BlogPost, BlogComment, ProjectDetail, Certificate, ResumeDownload

def seed_database():
    print("Seeding database...")

    
    VisitorLog.objects.all().delete()
    BlogPost.objects.all().delete()
    ProjectDetail.objects.all().delete()
    Certificate.objects.all().delete()
    ResumeDownload.objects.all().delete()

    
    certs_data = [
        {"title": "Core Java Specialization", "issuer": "Coursera / LearnQuest", "category": "Java", "verification_link": "https://coursera.org/verify/core-java", "preview_image": "https://images.unsplash.com/photo-1555066931-4365d14bab8c?q=80&w=400"},
        {"title": "Introduction to Java", "issuer": "Coursera / IBM", "category": "Java", "verification_link": "https://coursera.org/verify/intro-java", "preview_image": "https://images.unsplash.com/photo-1517694712202-14dd9538aa97?q=80&w=400"},
        {"title": "Object Oriented Programming in Java", "issuer": "Coursera / Duke University", "category": "Java", "verification_link": "https://coursera.org/verify/oop-java", "preview_image": "https://images.unsplash.com/photo-1515879218367-8466d910aaa4?q=80&w=400"},
        {"title": "Linux Commands & Shell Scripting", "issuer": "Coursera / IBM", "category": "Tools", "verification_link": "https://coursera.org/verify/linux-shell", "preview_image": "https://images.unsplash.com/photo-1629654297299-c8506221ca97?q=80&w=400"},
        {"title": "Python & Django Full Stack Developer", "issuer": "Brainybeam Info-Tech", "category": "Python", "verification_link": "#", "preview_image": "https://images.unsplash.com/photo-1504639725590-34d0984388bd?q=80&w=400"}
    ]
    for c in certs_data:
        Certificate.objects.create(**c)
    print("- Seeded certificates.")


    projects_data = [
        {
            "slug_name": "dreamland-travels",
            "title": "Dreamland Travels System",
            "description": "Full-stack tourism portal with integrated booking calendars, automatic invoice generation (PDF downloads), custom admin management panel, and emails validation.",
            "technologies": "Django, PostgreSQL, Bootstrap 5, ReportLab, SMTP API",
            "features": "Automatic PDF Invoice Generation\nInteractive Booking Calendar\nUser Auth & Profile management\nCustom validation checks\nVisual Admin Dashboard",
            "challenges": "Generating dynamic PDF tables with ReportLab dynamically while keeping server memory usage low during high traffic.",
            "solutions": "Implemented buffer-streamed writing so PDFs are generated on-the-fly and written directly to response streams without local disk overhead.",
            "thumbnail": "https://images.unsplash.com/photo-1488646953014-85cb44e25828?q=80&w=600",
            "demo_link": "https://dreamlandtravels.dhyan.dev"
        },
        {
            "slug_name": "ai-automation-workflow",
            "title": "AI Automation Workflow",
            "description": "Intelligent processing engine parsing customer inquiries. Uses OpenAI/Gemini models, semantic analysis, and LangChain memory structures for autonomous response dispatch.",
            "technologies": "Python, OpenAI GPT-4o, Gemini API, LangChain, Chroma DB",
            "features": "Semantic Text Classification\nLangChain memory stores\nMulti-Model LLM routing fallback\nChromaDB Vector Store RAG pipeline\nBackground scheduling tasks",
            "challenges": "High latency when chaining multiple generative model prompts together sequentially, leading to HTTP timeouts on client requests.",
            "solutions": "Refactored sequence pipes into asynchronous coroutines, feeding chunk streams directly back to client web sockets.",
            "thumbnail": "assets/images/ai-workflow.png",
            "demo_link": "https://ai-workflow.dhyan.dev"
        },
        {
            "slug_name": "api-integration-hub",
            "title": "API Integration Hub",
            "description": "Unified middleware webhook listener synchronizing payloads between Stripe, GitHub commits, and business messaging triggers via scalable backend endpoints.",
            "technologies": "Flask, Celery, Redis, Stripe API, GitHub Webhooks",
            "features": "Secure Signature Verification\nCelery background retry mechanisms\nLive console logger\nMulti-channel outputs dispatch (Slack, Discord)",
            "challenges": "Handling out-of-order webhook delivery from different vendors (like Stripe and GitHub) when updating sequential database states.",
            "solutions": "Utilized Redis distributed locking together with message timestamps to guard entry increments.",
            "thumbnail": "https://images.unsplash.com/photo-1558494949-ef010cbdcc31?q=80&w=600",
            "demo_link": "https://api-hub.dhyan.dev"
        },
        {
            "slug_name": "analytics-dashboard",
            "title": "Smart Analytics Dashboard",
            "description": "A high-fidelity administrative console visualization framework rendering real-time business health indices, server log parsing outputs, and user behaviors.",
            "technologies": "Django, SQLite, Chart.js, HTML5/CSS3, JavaScript ES6",
            "features": "Real-time activity feeds\nResponsive multi-chart canvas grids\nSecure user session track filters\nAdvanced date queries range inputs",
            "challenges": "Aggregating millions of tracking logs in raw SQLite database causing page loads to stall for seconds.",
            "solutions": "Added database indexing on timestamp columns and built hourly background aggregate models, accelerating query speeds by 200x.",
            "thumbnail": "https://images.unsplash.com/photo-1460925895917-afdab827c52f?q=80&w=600",
            "demo_link": "https://analytics.dhyan.dev"
        },
        {
            "slug_name": "gym-management",
            "title": "Gym Management System",
            "description": "Database dashboard managing member profiles, enrollment plans, daily schedules, monthly payouts trackers, and trainer assignments schemas.",
            "technologies": "Django, MySQL, Bootstrap 5 UI, AJAX Forms",
            "features": "Member attendance tracking\nAuto renew status warnings alerts\nRelational schemas trainers & rooms\nInvoice downloads & pdf printer",
            "challenges": "Complex membership expiry logic requiring daily cron checks to update status entries in MySQL database.",
            "solutions": "Wrote a custom Django management task and set up a Celery periodic chore to scan and alert ex-members automatically each morning.",
            "thumbnail": "https://images.unsplash.com/photo-1534438327276-14e5300c3a48?q=80&w=600",
            "demo_link": "https://gym.dhyan.dev"
        },
        {
            "slug_name": "restaurant-placing-engine",
            "title": "Restaurant Placing Engine",
            "description": "Real-time table-side order processing framework mapping chef dashboards, kitchen queue alerts, and billing receipts layouts.",
            "technologies": "Django Channels, SQLite, WebSockets, HTML5, CSS3",
            "features": "Instant orders dispatching\nChef dashboard ticket actions\nCustomer order follow-ups progress bar\nSplit-billing layout calc calculator",
            "challenges": "Keeping active kitchen dashboard state synchronized across multiple terminal touchpads without page refreshes.",
            "solutions": "Implemented Django Channels WebSockets groups, broadcasting json packets instantly on order status updates.",
            "thumbnail": "https://images.unsplash.com/photo-1555396273-367ea4eb4db5?q=80&w=600",
            "demo_link": "https://restaurant.dhyan.dev"
        }
    ]
    for p in projects_data:
        ProjectDetail.objects.create(**p)
    print("- Seeded project details.")

    # 3. Seed BlogPosts & Comments
    blog_posts = [
        {
            "title": "Demystifying RAG: Building Context-Aware LLM Applications",
            "summary": "Learn how Retrieval-Augmented Generation (RAG) bridges the gap between static LLM knowledge and real-time private datasets using Chroma DB and LangChain.",
            "category": "AI & LLM",
            "tags": "RAG, OpenAI, LangChain, VectorDB, Python",
            "content": """
<h3>What is Retrieval-Augmented Generation (RAG)?</h3>
<p>Large Language Models are incredibly capable, but they suffer from two major limitations: they are bound by their training cutoff dates, and they do not have access to your private, custom company data. Retrieval-Augmented Generation (RAG) is a design pattern that solves this by retrieving relevant text blocks from an external vector index and passing them into the model alongside your prompt.</p>

<h3>The Core Architecture of RAG</h3>
<p>A typical RAG pipeline contains three main phases:</p>
<ul>
    <li><strong>Ingestion:</strong> Splitting source documents (PDFs, Wikis) into manageable paragraphs, converting them into vector embeddings, and importing them into a specialized DB (like ChromaDB or Pinecone).</li>
    <li><strong>Retrieval:</strong> When a user poses a question, we embed that query and perform a similarity search to fetch the top 3-5 most mathematically relevant paragraphs.</li>
    <li><strong>Generation:</strong> We stuff the retrieved paragraphs into the LLM system prompt context, requesting the model to answer the query *only* based on the provided facts.</li>
</ul>

<h3>Implementing Simple Ingestion in Python</h3>
<pre><code>from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

# Load and split
loader = TextLoader("company_policy.txt")
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=55)
docs = splitter.split_documents(loader.load())

# Embed and store
db = Chroma.from_documents(docs, OpenAIEmbeddings())
</code></pre>
            """
        },
        {
            "title": "Optimizing Django Database Performance: Query Indexing & Prefetching",
            "summary": "Stop executing N+1 queries. Dive deep into select_related, prefetch_related, database indexes, and profiling tools to speed up page loads.",
            "category": "Backend",
            "tags": "Django, Postgres, Database, Optimization",
            "content": """
<h3>The Dreaded N+1 Problem in Django ORM</h3>
<p>Django renders SQL tables implicitly. If you loop over a list of items and access foreign key attributes without prepping the database pull, Django executes a fresh database select statement *for every single item*. This is known as the N+1 problem.</p>

<h3>Solving N+1 with select_related & prefetch_related</h3>
<p>Django provides two powerful methods to fetch related records in a single query:</p>
<ol>
    <li><strong>select_related:</strong> Performs an SQL INNER JOIN. Use this for single-value links: ForeignKeys and OneToOne relationships.</li>
    <li><strong>prefetch_related:</strong> Performs a separate SQL query for each relation and joins the results in Python memory. Use this for multi-value links: ManyToMany relationships and reverse ForeignKeys.</li>
</ol>

<pre><code># BAD: Execs 1 query for posts + N queries for post authors
posts = BlogPost.objects.filter(status='published')
for p in posts:
    print(p.author.name)

# GOOD: Execs exactly 1 JOIN query
posts = BlogPost.objects.select_related('author').filter(status='published')
for p in posts:
    print(p.author.name)
</code></pre>

<h3>Configuring Database Indexes</h3>
<p>To speed up filter operations, make sure to add `db_index=True` on fields that are frequently queried (like created_at, slug, or category names).</p>
            """
        },
        {
            "title": "Building a Sleek Portfolios Client Chatbot via APIs",
            "summary": "Configure a secure server endpoint and custom JavaScript widgets displaying a conversational AI assistant on your personal developer website.",
            "category": "Web Dev",
            "tags": "Gemini API, JavaScript, Webhooks, AJAX",
            "content": """
<h3>Why Add an AI Chatbot?</h3>
<p>A personal portfolio is a static document. Incorporating a responsive AI chatbot allows potential recruiters to hold dialogue, query your exact technical stack fit, ask details about specific projects, and immediately download resumes through prompts.</p>

<h3>Designing the Chatbot API Endpoint in Django</h3>
<p>We want to ensure our chatbot is lightweight, doesn't lock backend execution threads, and uses secure keys loaded from env configurations. Let's inspect the setup:</p>
<pre><code>import requests
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
@require_POST
def chatbot_message(request):
    question = request.POST.get('message', '').strip()
    # Call Gemini/OpenAI API...
    return JsonResponse({'reply': 'Hello! This is Ghanshyam_AI fallback response.'})
</code></pre>
            """
        }
    ]

    for bp in blog_posts:
        post = BlogPost.objects.create(
            title=bp["title"],
            summary=bp["summary"],
            category=bp["category"],
            tags=bp["tags"],
            content=bp["content"],
            views_count=random.randint(45, 320)
        )
       
        BlogComment.objects.create(
            post=post,
            name="Alicerecruiter",
            email="alice@hiring.com",
            content="This is incredibly informative! Great architectural breakdown."
        )
    print("- Seeded blog posts & comments.")

    
    devices = ['Desktop', 'Desktop', 'Mobile', 'Mobile', 'Mobile', 'Tablet']
    browsers = ['Chrome', 'Chrome', 'Chrome', 'Firefox', 'Safari', 'Safari', 'Edge']
    countries_cities = [
        ('India', 'Ahmedabad'), ('India', 'Mumbai'), ('India', 'Delhi'), ('India', 'Bangalore'),
        ('United States', 'San Francisco'), ('United States', 'New York'), ('United States', 'Austin'),
        ('United Kingdom', 'London'), ('Germany', 'Berlin'), ('Canada', 'Toronto'), ('Japan', 'Tokyo')
    ]
    urls = ['/', '/dashboard/', '/blog/', '/blog/demystifying-rag-building-context-aware-llm-applications', '/sitemap.xml']

    start_date = datetime.now() - timedelta(days=30)
    
    visitor_logs_to_create = []
    
   
    for day in range(30):
        current_day = start_date + timedelta(days=day)
        
        daily_count = random.randint(10, 45)
        
       
        if day in [5, 12, 19, 26]:
            daily_count += random.randint(15, 30)
            
        for _ in range(daily_count):
            country, city = random.choice(countries_cities)
            device = random.choice(devices)
            browser = random.choice(browsers)
            url = random.choice(urls)
            session_id = f"sess_{random.randint(100000, 999999)}"
            
           
            ip = f"{random.randint(1, 255)}.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(1, 255)}"
            
            log = VisitorLog(
                ip_address=ip,
                session_id=session_id,
                url=url,
                user_agent=f"Mozilla/5.0 ({device}; OS info) AppleWebKit/537.36 (KHTML, like Gecko) {browser}/120.0.0",
                device_type=device,
                browser_type=browser,
                country=country,
                city=city
            )
            visitor_logs_to_create.append(log)

    VisitorLog.objects.bulk_create(visitor_logs_to_create)
    
  
    all_logs = VisitorLog.objects.all().order_by('id')
    log_index = 0
    for day in range(30):
        current_day = start_date + timedelta(days=day)
        daily_count = random.randint(10, 45)
        if day in [5, 12, 19, 26]:
            daily_count += 20
            
        for _ in range(daily_count):
            if log_index < len(all_logs):
               
                h = random.randint(0, 23)
                m = random.randint(0, 59)
                timestamp = current_day.replace(hour=h, minute=m)
                
              
                VisitorLog.objects.filter(id=all_logs[log_index].id).update(timestamp=timestamp)
                log_index += 1

    print(f"- Seeded {log_index} visitor logs across last 30 days.")

  
    download_types = ['ats', 'portfolio', 'ats', 'ats']
    for _ in range(45):
        days_offset = random.randint(0, 29)
        dt = start_date + timedelta(days=days_offset, hours=random.randint(0,23), minutes=random.randint(0,59))
        dl = ResumeDownload.objects.create(
            resume_type=random.choice(download_types),
            ip_address=f"192.168.1.{random.randint(2, 254)}",
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0"
        )
        ResumeDownload.objects.filter(id=dl.id).update(timestamp=dt)
    print("- Seeded resume downloads tracking.")

   
    contact_messages_samples = [
        {"name": "Robert Dow", "email": "robert@tesla.com", "subject": "Django developer contract", "message": "Hi, I checked your project architectures and would love to setup a Call next week to discuss remote freelance options."},
        {"name": "Meera Patel", "email": "meera@techmahindra.co.in", "subject": "Interview Session scheduling", "message": "Dear Ghanshyam, we reviewed your Computer Engineering profiles and would like to schedule a virtual technical round. Mention availability."},
        {"name": "James Smith", "email": "j.smith@google.com", "subject": "Collab on RAG workflow", "message": "Interpreted your RAG pipeline descriptions from git and loved. Want to consult on a micro LLM connection project. Please contact me back."}
    ]
    for m in contact_messages_samples:
        day_offset = random.randint(1, 10)
        dt = datetime.now() - timedelta(days=day_offset)
        msg = ContactMessage.objects.create(
            name=m["name"],
            email=m["email"],
            subject=m["subject"],
            message=m["message"]
        )
        ContactMessage.objects.filter(id=msg.id).update(created_at=dt)
    print("- Seeded contact message logs.")

    print("\nDatabase Seeding Done successfully!")

if __name__ == "__main__":
    seed_database()
