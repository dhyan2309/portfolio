"""
Django REST Framework API views for the portfolio application.
Provides structured, production-ready endpoints for all portfolio models.
"""

from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.shortcuts import get_object_or_404
from django.db.models import Count, Q
from django_filters.rest_framework import DjangoFilterBackend

from .models import (
    ContactMessage, VisitorLog, BlogPost, 
    BlogComment, ProjectDetail, Certificate, ResumeDownload
)
from .serializers import (
    ContactMessageSerializer, VisitorLogSerializer, BlogPostSerializer,
    BlogPostListSerializer, BlogCommentSerializer, ProjectDetailSerializer,
    ProjectDetailListSerializer, CertificateSerializer, ResumeDownloadSerializer
)
from .github_integration import GitHubAPI, get_github_contribution_card
from .github_live import LiveGitHubRepo, get_live_repos_formatted
from .github_enhanced import EnhancedGitHubRepo, get_enhanced_github_profile


class ContactMessageViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing contact form messages.
    - POST: Submit a new contact message
    - GET (admin only): List all messages
    """
    
    queryset = ContactMessage.objects.all().order_by('-created_at')
    serializer_class = ContactMessageSerializer
    permission_classes = [AllowAny]  # Allow anyone to submit
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['is_read', 'created_at']
    search_fields = ['name', 'email', 'subject']
    
    def get_permissions(self):
        """Allow creation by anyone, but restrict list/detail to staff."""
        if self.action == 'create':
            return [AllowAny()]
        return [IsAuthenticated()]
    
    @action(detail=False, methods=['get'])
    def unread(self, request):
        """Get unread messages count and list."""
        unread_msgs = self.queryset.filter(is_read=False)
        serializer = self.get_serializer(unread_msgs, many=True)
        return Response({
            'count': unread_msgs.count(),
            'messages': serializer.data
        })
    
    @action(detail=True, methods=['post'])
    def mark_as_read(self, request, pk=None):
        """Mark a message as read."""
        message = self.get_object()
        message.is_read = True
        message.save()
        return Response({'status': 'Message marked as read'})


class VisitorLogViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for viewing visitor analytics (read-only, admin only).
    Tracks pageviews, devices, browsers, and geographic data.
    """
    
    queryset = VisitorLog.objects.all().order_by('-timestamp')
    serializer_class = VisitorLogSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['device_type', 'browser_type', 'country', 'city']
    search_fields = ['ip_address', 'url']
    
    @action(detail=False, methods=['get'])
    def summary(self, request):
        """Get visitor analytics summary."""
        total_visitors = self.queryset.values('ip_address').distinct().count()
        unique_countries = self.queryset.values('country').distinct().count()
        
        top_countries = self.queryset.values('country').annotate(
            count=Count('id')
        ).order_by('-count')[:5]
        
        top_browsers = self.queryset.values('browser_type').annotate(
            count=Count('id')
        ).order_by('-count')[:5]
        
        top_devices = self.queryset.values('device_type').annotate(
            count=Count('id')
        ).order_by('-count')
        
        return Response({
            'total_visitors': total_visitors,
            'unique_countries': unique_countries,
            'top_countries': list(top_countries),
            'top_browsers': list(top_browsers),
            'top_devices': list(top_devices)
        })


class BlogPostViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing blog posts.
    - GET: List published posts
    - POST: Create new post (admin only)
    - PATCH/PUT: Update post (admin only)
    """
    
    queryset = BlogPost.objects.filter(status='published').order_by('-created_at')
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'status']
    search_fields = ['title', 'content', 'tags']
    ordering_fields = ['created_at', 'views_count']
    
    def get_serializer_class(self):
        """Use lighter serializer for list view."""
        if self.action == 'list':
            return BlogPostListSerializer
        return BlogPostSerializer
    
    def get_permissions(self):
        """Allow creation/update only for staff."""
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAuthenticated()]
        return [AllowAny()]
    
    def perform_create(self, serializer):
        """Auto-generate slug and set status."""
        serializer.save()
    
    @action(detail=True, methods=['get'])
    def related(self, request, pk=None):
        """Get related blog posts in same category."""
        post = self.get_object()
        related_posts = BlogPost.objects.filter(
            Q(category=post.category) | Q(tags__icontains=post.tags.split(',')[0]) if post.tags else Q(category=post.category),
            status='published'
        ).exclude(id=post.id)[:5]
        
        serializer = BlogPostListSerializer(related_posts, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def categories(self, request):
        """Get list of all blog categories."""
        categories = self.queryset.values_list('category', flat=True).distinct()
        return Response({'categories': list(categories)})
    
    @action(detail=False, methods=['get'])
    def tags(self, request):
        """Get list of all tags (parsed from comma-separated fields)."""
        all_tags = set()
        for post in self.queryset.values_list('tags', flat=True):
            if post:
                all_tags.update([tag.strip() for tag in post.split(',')])
        return Response({'tags': sorted(list(all_tags))})


class BlogCommentViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing blog comments.
    - GET: List comments for a post
    - POST: Add a comment to a post
    """
    
    queryset = BlogComment.objects.all().order_by('created_at')
    serializer_class = BlogCommentSerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['post']
    
    @action(detail=False, methods=['post'])
    def create_comment(self, request):
        """Create a comment for a blog post."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class ProjectDetailViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing projects.
    - GET: List all projects
    - POST: Create new project (admin only)
    - GET /:slug/: Get specific project by slug
    """
    
    queryset = ProjectDetail.objects.all().order_by('-views_count')
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = []
    search_fields = ['title', 'description', 'technologies']
    ordering_fields = ['views_count', 'title']
    lookup_field = 'slug_name'
    
    def get_serializer_class(self):
        """Use lighter serializer for list view."""
        if self.action == 'list':
            return ProjectDetailListSerializer
        return ProjectDetailSerializer
    
    def get_permissions(self):
        """Allow creation/update only for staff."""
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAuthenticated()]
        return [AllowAny()]
    
    def retrieve(self, request, *args, **kwargs):
        """Retrieve project and increment view count."""
        instance = self.get_object()
        instance.views_count += 1
        instance.save()
        serializer = self.get_serializer(instance)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def technologies(self, request):
        """Get unique list of all technologies used across projects."""
        all_techs = set()
        for project in self.queryset:
            if project.technologies:
                all_techs.update([tech.strip() for tech in project.technologies.split(',')])
        return Response({'technologies': sorted(list(all_techs))})
    
    @action(detail=True, methods=['post'])
    def increment_views(self, request, slug_name=None):
        """Explicitly increment project view count."""
        project = self.get_object()
        project.views_count += 1
        project.save()
        return Response({'views_count': project.views_count})


class CertificateViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing certifications.
    - GET: List all certificates
    - POST: Add new certificate (admin only)
    """
    
    queryset = Certificate.objects.all().order_by('-created_at')
    serializer_class = CertificateSerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['category']
    search_fields = ['title', 'issuer', 'category']
    
    def get_permissions(self):
        """Allow creation/update only for staff."""
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAuthenticated()]
        return [AllowAny()]
    
    @action(detail=False, methods=['get'])
    def by_category(self, request):
        """Get certificates grouped by category."""
        categories = {}
        for cert in self.queryset:
            if cert.category not in categories:
                categories[cert.category] = []
            categories[cert.category].append(CertificateSerializer(cert).data)
        return Response(categories)


class ResumeDownloadViewSet(viewsets.ModelViewSet):
    """
    ViewSet for tracking resume downloads.
    - POST: Log a resume download
    - GET (admin only): View download statistics
    """
    
    queryset = ResumeDownload.objects.all().order_by('-timestamp')
    serializer_class = ResumeDownloadSerializer
    permission_classes = [AllowAny]
    
    def get_permissions(self):
        """Allow creation by anyone, but restrict list/detail to staff."""
        if self.action == 'create':
            return [AllowAny()]
        return [IsAuthenticated()]
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        """Get download statistics."""
        stats = {
            'total_downloads': self.queryset.count(),
            'ats_downloads': self.queryset.filter(resume_type='ats').count(),
            'portfolio_downloads': self.queryset.filter(resume_type='portfolio').count(),
        }
        return Response(stats)


class GitHubStatsViewSet(viewsets.ViewSet):
    """
    ViewSet for GitHub statistics and contribution data
    Fetches real data from GitHub API
    """
    permission_classes = [AllowAny]
    
    @action(detail=False, methods=['get'])
    def profile(self, request):
        """Get GitHub user profile"""
        username = request.query_params.get('username', 'dhyan2309')
        try:
            github = GitHubAPI(username)
            profile = github.get_user_profile()
            if profile:
                return Response({'status': 'success', 'data': profile})
            return Response(
                {'status': 'error', 'message': 'User not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        except Exception as e:
            return Response(
                {'status': 'error', 'message': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['get'])
    def repositories(self, request):
        """Get GitHub repositories"""
        username = request.query_params.get('username', 'dhyan2309')
        sort = request.query_params.get('sort', 'updated')
        per_page = int(request.query_params.get('per_page', 10))
        
        try:
            github = GitHubAPI(username)
            repos = github.get_repositories(sort=sort, per_page=per_page)
            return Response({
                'status': 'success',
                'count': len(repos),
                'data': repos
            })
        except Exception as e:
            return Response(
                {'status': 'error', 'message': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        """Get comprehensive GitHub statistics"""
        username = request.query_params.get('username', 'dhyan2309')
        try:
            github = GitHubAPI(username)
            stats = github.get_github_stats()
            if stats:
                return Response({'status': 'success', 'data': stats})
            return Response(
                {'status': 'error', 'message': 'Could not fetch stats'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        except Exception as e:
            return Response(
                {'status': 'error', 'message': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['get'])
    def contribution_card(self, request):
        """Get GitHub contribution card data"""
        username = request.query_params.get('username', 'dhyan2309')
        try:
            card = get_github_contribution_card(username)
            if card:
                return Response({'status': 'success', 'data': card})
            return Response(
                {'status': 'error', 'message': 'User not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        except Exception as e:
            return Response(
                {'status': 'error', 'message': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['get'])
    def languages(self, request):
        """Get programming languages across all repositories"""
        username = request.query_params.get('username', 'dhyan2309')
        try:
            github = GitHubAPI(username)
            repos = github.get_repositories(per_page=100)
            
            languages = {}
            for repo in repos:
                if repo['language']:
                    languages[repo['language']] = languages.get(repo['language'], 0) + 1
            
            # Sort by count
            sorted_langs = sorted(
                languages.items(),
                key=lambda x: x[1],
                reverse=True
            )
            
            return Response({
                'status': 'success',
                'data': [
                    {'name': lang, 'count': count}
                    for lang, count in sorted_langs
                ]
            })
        except Exception as e:
            return Response(
                {'status': 'error', 'message': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['get'])
    def activity(self, request):
        """Get recent activity status"""
        username = request.query_params.get('username', 'dhyan2309')
        try:
            github = GitHubAPI(username)
            activity = github.get_contribution_streak()
            return Response({'status': 'success', 'data': activity})
        except Exception as e:
            return Response(
                {'status': 'error', 'message': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class LiveRepositoriesViewSet(viewsets.ViewSet):
    """
    ViewSet for live GitHub repositories with real-time data
    """
    permission_classes = [AllowAny]
    
    @action(detail=False, methods=['get'])
    def all(self, request):
        """Get all live repositories"""
        username = request.query_params.get('username', 'dhyan2309')
        limit = int(request.query_params.get('limit', 20))
        sort_by = request.query_params.get('sort', 'updated')
        
        try:
            github = LiveGitHubRepo(username)
            repos = github.get_live_repositories(sort_by=sort_by, limit=limit)
            return Response({
                'status': 'success',
                'count': len(repos),
                'data': repos
            })
        except Exception as e:
            return Response(
                {'status': 'error', 'message': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['get'])
    def trending(self, request):
        """Get trending repositories (most starred)"""
        username = request.query_params.get('username', 'dhyan2309')
        limit = int(request.query_params.get('limit', 5))
        
        try:
            github = LiveGitHubRepo(username)
            repos = github.get_trending_repos(limit=limit)
            return Response({
                'status': 'success',
                'count': len(repos),
                'data': repos
            })
        except Exception as e:
            return Response(
                {'status': 'error', 'message': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['get'])
    def recent(self, request):
        """Get recently updated repositories"""
        username = request.query_params.get('username', 'dhyan2309')
        limit = int(request.query_params.get('limit', 10))
        
        try:
            github = LiveGitHubRepo(username)
            repos = github.get_recent_activity(limit=limit)
            return Response({
                'status': 'success',
                'count': len(repos),
                'data': repos
            })
        except Exception as e:
            return Response(
                {'status': 'error', 'message': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['get'])
    def detail(self, request):
        """Get detailed information for a specific repository"""
        username = request.query_params.get('username', 'dhyan2309')
        repo_name = request.query_params.get('repo_name')
        
        if not repo_name:
            return Response(
                {'status': 'error', 'message': 'repo_name parameter required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            github = LiveGitHubRepo(username)
            repo = github.get_repo_details(repo_name)
            if repo:
                return Response({'status': 'success', 'data': repo})
            return Response(
                {'status': 'error', 'message': 'Repository not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        except Exception as e:
            return Response(
                {'status': 'error', 'message': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['get'])
    def languages(self, request):
        """Get language statistics"""
        username = request.query_params.get('username', 'dhyan2309')
        
        try:
            github = LiveGitHubRepo(username)
            stats = github.get_language_stats()
            return Response({
                'status': 'success',
                'data': stats
            })
        except Exception as e:
            return Response(
                {'status': 'error', 'message': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['get'])
    def contributions(self, request):
        """Get contribution statistics"""
        username = request.query_params.get('username', 'dhyan2309')
        
        try:
            github = LiveGitHubRepo(username)
            contribs = github.get_user_contributions()
            if contribs:
                return Response({
                    'status': 'success',
                    'data': contribs
                })
            return Response(
                {'status': 'error', 'message': 'Could not fetch contributions'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        except Exception as e:
            return Response(
                {'status': 'error', 'message': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['get'])
    def badges(self, request):
        """Get GitHub badges for a repository"""
        username = request.query_params.get('username', 'dhyan2309')
        repo_name = request.query_params.get('repo_name')
        
        if not repo_name:
            return Response(
                {'status': 'error', 'message': 'repo_name parameter required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            github = EnhancedGitHubRepo(username)
            badges = github.get_repository_badges(repo_name)
            return Response({
                'status': 'success',
                'data': badges
            })
        except Exception as e:
            return Response(
                {'status': 'error', 'message': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['get'])
    def contributors(self, request):
        """Get top contributors for a repository"""
        username = request.query_params.get('username', 'dhyan2309')
        repo_name = request.query_params.get('repo_name')
        limit = int(request.query_params.get('limit', 10))
        
        if not repo_name:
            return Response(
                {'status': 'error', 'message': 'repo_name parameter required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            github = EnhancedGitHubRepo(username)
            contributors = github.get_contributors(repo_name, limit=limit)
            return Response({
                'status': 'success',
                'count': len(contributors),
                'data': contributors
            })
        except Exception as e:
            return Response(
                {'status': 'error', 'message': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['get'])
    def releases(self, request):
        """Get latest releases for a repository"""
        username = request.query_params.get('username', 'dhyan2309')
        repo_name = request.query_params.get('repo_name')
        limit = int(request.query_params.get('limit', 5))
        
        if not repo_name:
            return Response(
                {'status': 'error', 'message': 'repo_name parameter required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            github = EnhancedGitHubRepo(username)
            releases = github.get_repo_releases(repo_name, limit=limit)
            return Response({
                'status': 'success',
                'count': len(releases),
                'data': releases
            })
        except Exception as e:
            return Response(
                {'status': 'error', 'message': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['get'])
    def readme(self, request):
        """Get README content for a repository"""
        username = request.query_params.get('username', 'dhyan2309')
        repo_name = request.query_params.get('repo_name')
        
        if not repo_name:
            return Response(
                {'status': 'error', 'message': 'repo_name parameter required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            github = EnhancedGitHubRepo(username)
            readme = github.get_readme_content(repo_name)
            return Response({
                'status': 'success',
                'data': {
                    'repo_name': repo_name,
                    'readme': readme or 'No README found'
                }
            })
        except Exception as e:
            return Response(
                {'status': 'error', 'message': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['get'])
    def enhanced_profile(self, request):
        """Get enhanced profile summary"""
        username = request.query_params.get('username', 'dhyan2309')
        
        try:
            profile = get_enhanced_github_profile(username)
            return Response({
                'status': 'success',
                'data': profile
            })
        except Exception as e:
            return Response(
                {'status': 'error', 'message': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
