from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views, drf_views

# DRF Router for structured REST endpoints
router = DefaultRouter()
router.register(r'contacts', drf_views.ContactMessageViewSet, basename='contact-message')
router.register(r'visitors', drf_views.VisitorLogViewSet, basename='visitor-log')
router.register(r'blog-posts', drf_views.BlogPostViewSet, basename='blog-post')
router.register(r'blog-comments', drf_views.BlogCommentViewSet, basename='blog-comment')
router.register(r'projects', drf_views.ProjectDetailViewSet, basename='project-detail')
router.register(r'certificates', drf_views.CertificateViewSet, basename='certificate')
router.register(r'resume-downloads', drf_views.ResumeDownloadViewSet, basename='resume-download')
router.register(r'github', drf_views.GitHubStatsViewSet, basename='github-stats')
router.register(r'github-live', drf_views.LiveRepositoriesViewSet, basename='github-live')

# Keep legacy views for backward compatibility
urlpatterns = [
    # DRF API endpoints
    path('', include(router.urls)),
    
    # Legacy endpoints (backward compatibility)
    path('contact/', views.submit_contact_form, name='submit_contact_form'),
    path('chatbot/', views.chatbot_api, name='chatbot_api'),
    path('github-repos/', views.github_repos_api, name='github_repos_api'),
    path('certificates-legacy/', views.certificates_api, name='certificates_api'),
    path('projects-legacy/', views.projects_api, name='projects_api'),
    path('track-analytics/', views.track_analytics_api, name='track_analytics_api'),
    path('dashboard-data/', views.dashboard_data_api, name='dashboard_data_api'),
    path('blog-comment/', views.blog_comment_api, name='blog_comment_api'),
]
