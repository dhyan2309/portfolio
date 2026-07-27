#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from portfolio_api.models import ProjectDetail, Certificate, BlogPost, ContactMessage

print('\n' + '='*60)
print('DATABASE CONTENT VERIFICATION')
print('='*60)

projects = ProjectDetail.objects.all()
print(f'\n📦 PROJECTS: {projects.count()}')
for proj in projects[:5]:
    print(f'   • {proj.title} (Views: {proj.views_count})')

certs = Certificate.objects.all()
print(f'\n🎓 CERTIFICATES: {certs.count()}')
for cert in certs[:3]:
    print(f'   • {cert.title} ({cert.issuer})')

posts = BlogPost.objects.all()
print(f'\n📝 BLOG POSTS: {posts.count()}')
for post in posts[:3]:
    print(f'   • {post.title}')

messages = ContactMessage.objects.all()
print(f'\n💬 CONTACT MESSAGES: {messages.count()}')

print('\n' + '='*60 + '\n')
