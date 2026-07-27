"""
Custom Django management command to seed the portfolio database with sample data.
Usage: python manage.py seed_portfolio
"""

import json
from django.core.management.base import BaseCommand, CommandError
from django.utils.text import slugify
from portfolio_api.models import (
    ProjectDetail, Certificate, BlogPost, BlogComment
)


class Command(BaseCommand):
    help = 'Populates the database with portfolio data'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('🚀 Starting portfolio database seeding...'))
        
        # Seed Projects
        self.seed_projects()
        
        # Seed Certificates
        self.seed_certificates()
        
        # Seed Blog Posts
        self.seed_blog_posts()
        
        self.stdout.write(self.style.SUCCESS('✅ Database seeding completed successfully!'))

    def seed_projects(self):
        """Seed project data."""
        self.stdout.write(self.style.HTTP_INFO('📦 Seeding Projects...'))
        
        projects_data = [
            {
                'slug_name': 'dreamland-travels',
                'title': 'Dreamland Travels - Tourism Booking Portal',
                'description': 'A comprehensive tourism and travel booking platform with package management, user authentication, and PDF invoice generation.',
                'thumbnail': 'https://images.unsplash.com/photo-1488646953014-85cb44e25828?q=80&w=800',
                'github_link': 'https://github.com/dhyan2309/dreamland-travels',
                'demo_link': 'https://dreamland-travels.demo.com',
                'technologies': 'Python, Django, MySQL, JavaScript, Bootstrap 5, ReportLab',
                'features': 'Package browsing and filtering\nUser account management\nBooking system with payment integration\nPDF invoice generation\nAdmin dashboard for package management\nEmail notification system',
                'challenges': 'Implementing secure payment gateway integration, Managing complex booking workflows, Handling concurrent user requests, PDF generation with dynamic data',
                'solutions': 'Integrated Razorpay/Stripe APIs with proper error handling, Used Django transactions for atomic operations, Implemented caching and database indexing, Used ReportLab for server-side PDF generation'
            },
            {
                'slug_name': 'gym-management-system',
                'title': 'Gym Management System - Enterprise Solution',
                'description': 'A complete gym management platform featuring member registration, attendance tracking, billing automation, and class scheduling.',
                'thumbnail': 'https://images.unsplash.com/photo-1534438327276-14e5300c3a48?q=80&w=800',
                'github_link': 'https://github.com/dhyan2309/gym-management-system',
                'demo_link': 'https://gym-management.demo.com',
                'technologies': 'Python, Django, PostgreSQL, React, Tailwind CSS',
                'features': 'Member registration and profiles\nAttendance tracking system\nBilling and subscription management\nClass scheduling and booking\nTrainer assignment system\nSMS/Email notifications\nAdmin analytics dashboard',
                'challenges': 'Real-time attendance tracking, Complex billing calculations, Handling peak traffic, Scaling database queries',
                'solutions': 'Used QR code based attendance system, Implemented automated billing cycles, Added Redis caching for frequently accessed data, Optimized database queries with indexing and prefetch_related'
            },
            {
                'slug_name': 'api-integration-hub',
                'title': 'Third-Party API Integration Hub - Enterprise REST API',
                'description': 'Enterprise-grade API integration system supporting multiple third-party services with transaction pipelines, dynamic webhooks, and comprehensive logging.',
                'thumbnail': 'https://images.unsplash.com/photo-1517694712202-14dd9538aa97?q=80&w=800',
                'github_link': 'https://github.com/dhyan2309/task-3-Third-Party-API-Integration-REST-APIWebhook-',
                'demo_link': 'https://api-hub.demo.com',
                'technologies': 'Python, Flask, Celery, Redis, PostgreSQL, Docker',
                'features': 'Multiple API connector modules\nAsynchronous task processing with Celery\nWebhook event listener system\nTransaction logging and audit trails\nError handling and retry mechanisms\nAPI authentication and rate limiting',
                'challenges': 'Handling asynchronous task failures, Managing webhook delivery reliability, Scaling message queues, Debugging distributed system issues',
                'solutions': 'Implemented exponential backoff for retries, Used dead letter queues for failed webhooks, Deployed Redis sentinel for high availability, Added comprehensive request/response logging'
            },
            {
                'slug_name': 'custom-analytics-dashboard',
                'title': 'Custom Analytics Dashboard - Real-time Intelligence Platform',
                'description': 'Intelligent Django-powered analytics dashboard with real-time data visualization, SVG graph rendering, and comprehensive visitor telemetry.',
                'thumbnail': 'https://images.unsplash.com/photo-1551288049-bebda4e38f71?q=80&w=800',
                'github_link': 'https://github.com/dhyan2309/task-2-Custom-Dashboard',
                'demo_link': 'https://analytics-dashboard.demo.com',
                'technologies': 'Python, Django, JavaScript, Chart.js, D3.js, SQLite/PostgreSQL',
                'features': 'Real-time visitor tracking\nGeolocation-based analytics\nDevice and browser statistics\nTraffic heatmaps\nCustom report generation\nExport to CSV/PDF\nAPI endpoint monitoring',
                'challenges': 'Real-time data aggregation, Handling large datasets, Browser compatibility for SVG rendering, Performance optimization',
                'solutions': 'Used Django signals and Celery for background aggregation, Implemented data pagination and lazy loading, Used Chart.js for cross-browser compatibility, Added database query optimization and indexing'
            }
        ]
        
        for proj_data in projects_data:
            obj, created = ProjectDetail.objects.update_or_create(
                slug_name=proj_data['slug_name'],
                defaults={
                    'title': proj_data['title'],
                    'description': proj_data['description'],
                    'thumbnail': proj_data['thumbnail'],
                    'github_link': proj_data['github_link'],
                    'demo_link': proj_data['demo_link'],
                    'technologies': proj_data['technologies'],
                    'features': proj_data['features'],
                    'challenges': proj_data['challenges'],
                    'solutions': proj_data['solutions'],
                }
            )
            status_msg = '✅ Updated' if not created else '✨ Created'
            self.stdout.write(f"  {status_msg}: {proj_data['title']}")

    def seed_certificates(self):
        """Seed certification data."""
        self.stdout.write(self.style.HTTP_INFO('🎓 Seeding Certificates...'))
        
        certificates_data = [
            {
                'title': 'Advanced Python for Data Science',
                'issuer': 'Coursera',
                'category': 'Python',
                'preview_image': 'https://images.unsplash.com/photo-1588009335941-b0dd1d842ff7?q=80&w=400',
                'download_url': '#',
                'verification_link': 'https://coursera.org/verify/XXXX'
            },
            {
                'title': 'Django for Web Development',
                'issuer': 'Coursera',
                'category': 'Django',
                'preview_image': 'https://images.unsplash.com/photo-1537694712202-14dd9538aa97?q=80&w=400',
                'download_url': '#',
                'verification_link': 'https://coursera.org/verify/XXXX'
            },
            {
                'title': 'Generative AI with LLMs',
                'issuer': 'Coursera',
                'category': 'AI/ML',
                'preview_image': 'https://images.unsplash.com/photo-1677442d019cecf26b2c1a1c1c1c1c1?q=80&w=400',
                'download_url': '#',
                'verification_link': 'https://coursera.org/verify/XXXX'
            },
            {
                'title': 'REST APIs and Microservices',
                'issuer': 'Udemy',
                'category': 'Backend',
                'preview_image': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?q=80&w=400',
                'download_url': '#',
                'verification_link': 'https://udemy.com/course/verify/XXXX'
            },
            {
                'title': 'Database Design and Optimization',
                'issuer': 'Coursera',
                'category': 'Databases',
                'preview_image': 'https://images.unsplash.com/photo-1570303295255-a0c8e0f9f1e8?q=80&w=400',
                'download_url': '#',
                'verification_link': 'https://coursera.org/verify/XXXX'
            },
            {
                'title': 'Cloud Architecture with AWS',
                'issuer': 'Coursera',
                'category': 'Cloud',
                'preview_image': 'https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?q=80&w=400',
                'download_url': '#',
                'verification_link': 'https://coursera.org/verify/XXXX'
            }
        ]
        
        for cert_data in certificates_data:
            obj, created = Certificate.objects.update_or_create(
                title=cert_data['title'],
                issuer=cert_data['issuer'],
                defaults={
                    'category': cert_data['category'],
                    'preview_image': cert_data['preview_image'],
                    'download_url': cert_data['download_url'],
                    'verification_link': cert_data['verification_link'],
                }
            )
            status_msg = '✅ Updated' if not created else '✨ Created'
            self.stdout.write(f"  {status_msg}: {cert_data['title']}")

    def seed_blog_posts(self):
        """Seed blog post data."""
        self.stdout.write(self.style.HTTP_INFO('📝 Seeding Blog Posts...'))
        
        blog_posts_data = [
            {
                'title': 'Building Scalable Django Applications',
                'category': 'Django',
                'tags': 'Python, Django, Scalability, Best Practices',
                'summary': 'Learn how to architect Django applications that can handle millions of requests.',
                'content': 'Django is a powerful framework for building web applications. In this post, we explore best practices for creating scalable Django applications...',
                'image_url': 'https://images.unsplash.com/photo-1517694712202-14dd9538aa97?q=80&w=800'
            },
            {
                'title': 'Introduction to RAG with LangChain',
                'category': 'AI/ML',
                'tags': 'LangChain, RAG, AI, Machine Learning',
                'summary': 'Understand Retrieval-Augmented Generation and how to implement it using LangChain.',
                'content': 'Retrieval-Augmented Generation (RAG) is a powerful technique for building AI applications. This post covers the fundamentals and practical implementation...',
                'image_url': 'https://images.unsplash.com/photo-1677442d019cecf26b2c1a1c1c1c1?q=80&w=800'
            },
            {
                'title': 'Database Optimization Techniques',
                'category': 'Databases',
                'tags': 'SQL, Optimization, Performance, Indexing',
                'summary': 'Improve your database performance with these proven optimization strategies.',
                'content': 'Database performance is critical for modern applications. Learn about indexing, query optimization, and caching strategies...',
                'image_url': 'https://images.unsplash.com/photo-1570303295255-a0c8e0f9f1e8?q=80&w=800'
            },
            {
                'title': 'REST API Design Best Practices',
                'category': 'Backend',
                'tags': 'REST, API Design, Backend, Best Practices',
                'summary': 'Design robust and user-friendly REST APIs following industry standards.',
                'content': 'Building good APIs is essential for modern software development. This guide covers RESTful principles, versioning, error handling, and more...',
                'image_url': 'https://images.unsplash.com/photo-1558618666-fcd25c85cd64?q=80&w=800'
            },
            {
                'title': 'Async Task Processing with Celery',
                'category': 'Backend',
                'tags': 'Celery, Async, Task Queue, Python',
                'summary': 'Master asynchronous task processing to improve application responsiveness.',
                'content': 'Celery is a powerful distributed task queue for Python. Learn how to implement background jobs, scheduled tasks, and real-time monitoring...',
                'image_url': 'https://images.unsplash.com/photo-1517694712202-14dd9538aa97?q=80&w=800'
            }
        ]
        
        for blog_data in blog_posts_data:
            slug = slugify(blog_data['title'])
            obj, created = BlogPost.objects.update_or_create(
                slug=slug,
                defaults={
                    'title': blog_data['title'],
                    'category': blog_data['category'],
                    'tags': blog_data['tags'],
                    'summary': blog_data['summary'],
                    'content': blog_data['content'],
                    'image_url': blog_data['image_url'],
                    'status': 'published'
                }
            )
            status_msg = '✅ Updated' if not created else '✨ Created'
            self.stdout.write(f"  {status_msg}: {blog_data['title']}")

