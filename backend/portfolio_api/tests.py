import os
import json
from django.test import TestCase, Client
from django.urls import reverse
from django.utils.text import slugify
from unittest.mock import patch, MagicMock

from .models import (
    ContactMessage, VisitorLog, BlogPost, 
    BlogComment, ProjectDetail, Certificate, ResumeDownload
)

class PortfolioModelsTestCase(TestCase):
    def setUp(self):
        # Setup mock entities for model constraints validation
        self.message = ContactMessage.objects.create(
            name="Alice Dev",
            email="alice@test.com",
            subject="System query",
            message="Interested in configuring pipelines."
        )
        self.log = VisitorLog.objects.create(
            ip_address="192.168.1.10",
            session_id="session_test_xyz",
            url="/",
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0",
            device_type="Desktop",
            browser_type="Chrome",
            country="India",
            city="Ahmedabad"
        )
        self.post = BlogPost.objects.create(
            title="Optimizing Python Backend Queries",
            slug=slugify("Optimizing Python Backend Queries"),
            summary="A deep dive guide to indexing models in Django app layers.",
            content="<h3>Step 1. Database Indexing</h3><p>Ensure query speeds are optimized.</p>",
            category="Backend",
            tags="Python,Django,SQL",
            status="published"
        )
        self.comment = BlogComment.objects.create(
            post=self.post,
            name="Bob Reader",
            email="bob@reader.org",
            content="This helped minimize my database latency by 40%."
        )
        self.project = ProjectDetail.objects.create(
            title="AI Integration Hub",
            slug_name="ai-integration-hub",
            description="Enterprise router processing REST and webhooks flows.",
            thumbnail="https://example.com/thumb.png",
            github_link="https://github.com/dhyan2309/ai-integration-hub",
            demo_link="https://demo.example.com",
            technologies="Python,LangChain,Vite",
            features="Classifies webhooks\nGenerates vector maps\nActive caching",
            challenges="Faced high latency in LangChain classifications pipeline.",
            solutions="Integrated local cache memory database layer."
        )
        self.cert = Certificate.objects.create(
            title="IBM Python Advanced Certificate Degree",
            issuer="IBM Platform",
            category="Python Engineering",
            preview_image="assets/cert.png",
            download_url="https://verify.ibm.com/download",
            verification_link="https://verify.ibm.com/credential/12345"
        )
        self.download = ResumeDownload.objects.create(
            resume_type="ats",
            ip_address="10.0.0.5",
            user_agent="Firefox Browser"
        )

    def test_model_creation_and_attributes(self):
        # 1. Contact message assertions
        self.assertEqual(self.message.name, "Alice Dev")
        self.assertEqual(str(self.message), "Message from Alice Dev - System query")

        # 2. Visitor log assertions
        self.assertEqual(self.log.device_type, "Desktop")
        self.assertEqual(self.log.browser_type, "Chrome")
        self.assertEqual(self.log.country, "India")

        # 3. Blog post & comments assertions
        self.assertEqual(self.post.views_count, 0)
        self.assertEqual(self.comment.post.title, "Optimizing Python Backend Queries")
        self.assertEqual(str(self.comment), "Comment by Bob Reader on Optimizing Python Backend Queries")

        # 4. Project Detail specifications
        self.assertEqual(self.project.slug_name, "ai-integration-hub")
        self.assertEqual(len(self.project.technologies.split(',')), 3)

        # 5. Credentials certificates
        self.assertEqual(self.cert.issuer, "IBM Platform")

        # 6. Resume logged downloads assertions
        self.assertEqual(self.download.resume_type, "ats")


class PortfolioViewsTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        
        # Seed simple project database for views lookup
        self.project = ProjectDetail.objects.create(
            title="Dreamland Travels",
            slug_name="dreamland-travels",
            description="Django tourism system.",
            thumbnail="https://example.com/travel.png",
            github_link="https://github.com/dhyan2309/dreamland",
            demo_link="https://demo.dreamland.com",
            technologies="Python,Django,SQLite",
            features="Active invoice processing\nReceipt triggers",
            challenges="Mock details system config loops.",
            solutions="Updated routers settings database targets."
        )
        
        # Seed a blog post
        self.post = BlogPost.objects.create(
            title="Getting Started with LangChain",
            slug="getting-started-with-langchain",
            summary="A quick walkthrough of LLM routers configurations.",
            content="<p>Context routing logic here.</p>",
            category="AI",
            tags="LangChain,RAG",
            status="published"
        )

    def test_meta_seo_endpoints(self):
        # Test sitemap config router
        response = self.client.get(reverse('sitemap'))
        self.assertEqual(response.status_code, 200)
        self.assertIn('application/xml', response['Content-Type'])
        self.assertIn('/getting-started-with-langchain/', response.content.decode('utf-8')) # Check slug is indexed

        # Test robots.txt configuration
        response = self.client.get(reverse('robots_txt'))
        self.assertEqual(response.status_code, 200)
        self.assertIn('text/plain', response['Content-Type'])
        self.assertIn('Disallow: /dashboard/', response.content.decode('utf-8'))

    def test_certificates_api_list(self):
        # Create a certificate
        Certificate.objects.create(
            title="Professional AI Engineer",
            issuer="Duke University",
            category="AI Tools"
        )
        response = self.client.get(reverse('certificates_api'))
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertEqual(data['status'], 'success')
        self.assertEqual(len(data['data']), 1)
        self.assertEqual(data['data'][0]['issuer'], 'Duke University')

    def test_projects_api_query(self):
        # Test fetch all summary view
        response = self.client.get(reverse('projects_api'))
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertEqual(data['status'], 'success')
        self.assertEqual(len(data['data']), 1)
        self.assertEqual(data['data'][0]['slug_name'], 'dreamland-travels')

        # Test fetch specific project specifications detail view
        response = self.client.get(reverse('projects_api') + "?slug=dreamland-travels")
        self.assertEqual(response.status_code, 200)
        detail_data = json.loads(response.content)
        self.assertEqual(detail_data['status'], 'success')
        self.assertEqual(detail_data['data']['title'], 'Dreamland Travels')
        self.assertEqual(detail_data['data']['views_count'], 1) # increment checked

    def test_submit_contact_form_errors_and_mocks(self):
        # Test validation error - missing fields
        payload = {
            'name': 'Dave Test',
            'subject': 'Inquiry context'
            # email and message are missing!
        }
        response = self.client.post(
            reverse('submit_contact_form'),
            data=json.dumps(payload),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 400)
        data = json.loads(response.content)
        self.assertEqual(data['status'], 'error')

        # Test successful submission with reCAPTCHA mock token check
        payload_valid = {
            'name': 'Ghanshyam Reviewer',
            'email': 'reviewer@test.com',
            'subject': 'Job Opportunity',
            'message': 'We would like to interview you for a Python Developer position.',
            'recaptcha_token': 'mock_token_success'
        }
        
        # Mock requests.post for Google captcha verify response
        with patch('requests.post') as mock_post:
            mock_response = MagicMock()
            mock_response.status_code = 200
            mock_response.json.return_value = {'success': True}
            mock_post.return_value = mock_response

            response = self.client.post(
                reverse('submit_contact_form'),
                data=json.dumps(payload_valid),
                content_type='application/json'
            )
            self.assertEqual(response.status_code, 201)
            response_json = json.loads(response.content)
            self.assertEqual(response_json['status'], 'success')
            self.assertIn('Form submitted successfully', response_json['message'])

            # Confirm instance is logged in Database
            self.assertTrue(ContactMessage.objects.filter(name='Ghanshyam Reviewer').exists())

    @patch.dict(os.environ, {"GEMINI_API_KEY": ""})
    def test_chatbot_fallback_engine(self):
        # Test greeting question fallback
        payload_greet = {'message': 'Hello there!'}
        response = self.client.post(
            reverse('chatbot_api'),
            data=json.dumps(payload_greet),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertEqual(data['status'], 'success')
        self.assertIn("Ghanshyam", data['reply'])

        # Test profile matching fallback
        payload_skills = {'message': 'tell me about your python skills'}
        response = self.client.post(
            reverse('chatbot_api'),
            data=json.dumps(payload_skills),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data_skills = json.loads(response.content)
        self.assertEqual(data_skills['status'], 'success')
        self.assertIn('Python (Expert)', data_skills['reply'])

    def test_track_analytics_api_events(self):
        # Log a resume download event count
        payload = {
            'event_type': 'resume_download',
            'meta': { 'resume_type': 'ats' }
        }
        response = self.client.post(
            reverse('track_analytics_api'),
            data=json.dumps(payload),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertEqual(data['status'], 'success')
        self.assertEqual(ResumeDownload.objects.filter(resume_type='ats').count(), 1)

    def test_dashboard_data_aggregations(self):
        # Seed a database visitor hit
        VisitorLog.objects.create(
            ip_address="1.2.3.4",
            session_id="dashboard_test",
            url="/",
            user_agent="Safari test",
            device_type="Tablet",
            browser_type="Safari",
            country="United States",
            city="Boston"
        )
        
        response = self.client.get(reverse('dashboard_data_api'))
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertEqual(data['status'], 'success')
        
        stats = data['stats']
        charts = data['charts']
        
        # Verify telemetry format structure
        self.assertIn('total_visitors', stats)
        self.assertIn('total_downloads', stats)
        self.assertIn('devices', charts)
        self.assertIn('countries', charts)
        
        # Verify seeded tablet is aggregated
        self.assertIn('Tablet', charts['devices']['labels'])
        self.assertIn(1, charts['devices']['data'])

    def test_blog_comment_creation_api(self):
        payload = {
            'post_id': self.post.id,
            'name': 'Critic John',
            'email': 'critic@test.com',
            'content': 'This post contains solid architectural advice.'
        }
        response = self.client.post(
            reverse('blog_comment_api'),
            data=json.dumps(payload),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.content)
        self.assertEqual(data['status'], 'success')
        self.assertEqual(data['comment']['name'], 'Critic John')
        self.assertTrue(BlogComment.objects.filter(name='Critic John').exists())
