from rest_framework import serializers
from .models import (
    ContactMessage, VisitorLog, BlogPost, 
    BlogComment, ProjectDetail, Certificate, ResumeDownload
)


class ContactMessageSerializer(serializers.ModelSerializer):
    """Serializer for contact form messages."""
    
    class Meta:
        model = ContactMessage
        fields = ['id', 'name', 'email', 'subject', 'message', 'is_read', 'created_at']
        read_only_fields = ['id', 'created_at']


class VisitorLogSerializer(serializers.ModelSerializer):
    """Serializer for visitor analytics logs."""
    
    class Meta:
        model = VisitorLog
        fields = ['id', 'ip_address', 'session_id', 'url', 'device_type', 'browser_type', 'country', 'city', 'timestamp']
        read_only_fields = ['id', 'timestamp']


class BlogCommentSerializer(serializers.ModelSerializer):
    """Serializer for blog post comments."""
    
    class Meta:
        model = BlogComment
        fields = ['id', 'post', 'name', 'email', 'content', 'created_at']
        read_only_fields = ['id', 'created_at']


class BlogPostSerializer(serializers.ModelSerializer):
    """Serializer for blog posts with optional comments."""
    
    comments = BlogCommentSerializer(many=True, read_only=True)
    comments_count = serializers.SerializerMethodField()
    tags_list = serializers.SerializerMethodField()
    
    class Meta:
        model = BlogPost
        fields = ['id', 'title', 'slug', 'summary', 'content', 'category', 'tags', 'tags_list', 
                  'image_url', 'views_count', 'status', 'created_at', 'updated_at', 'comments', 'comments_count']
        read_only_fields = ['id', 'slug', 'created_at', 'updated_at']
    
    def get_comments_count(self, obj):
        return obj.comments.count()
    
    def get_tags_list(self, obj):
        """Convert comma-separated tags string to list."""
        if obj.tags:
            return [tag.strip() for tag in obj.tags.split(',') if tag.strip()]
        return []


class BlogPostListSerializer(serializers.ModelSerializer):
    """Lighter serializer for blog post list views."""
    
    tags_list = serializers.SerializerMethodField()
    comments_count = serializers.SerializerMethodField()
    
    class Meta:
        model = BlogPost
        fields = ['id', 'title', 'slug', 'summary', 'category', 'tags_list', 'image_url', 
                  'views_count', 'created_at', 'comments_count']
    
    def get_tags_list(self, obj):
        if obj.tags:
            return [tag.strip() for tag in obj.tags.split(',') if tag.strip()]
        return []
    
    def get_comments_count(self, obj):
        return obj.comments.count()


class ProjectDetailSerializer(serializers.ModelSerializer):
    """Serializer for project details with parsed list fields."""
    
    technologies_list = serializers.SerializerMethodField()
    features_list = serializers.SerializerMethodField()
    
    class Meta:
        model = ProjectDetail
        fields = ['id', 'slug_name', 'title', 'description', 'thumbnail', 'github_link', 
                  'demo_link', 'technologies', 'technologies_list', 'features', 'features_list',
                  'challenges', 'solutions', 'views_count']
        read_only_fields = ['id', 'views_count']
    
    def get_technologies_list(self, obj):
        """Convert comma-separated tech string to list."""
        if obj.technologies:
            return [tech.strip() for tech in obj.technologies.split(',') if tech.strip()]
        return []
    
    def get_features_list(self, obj):
        """Convert newline-separated features string to list."""
        if obj.features:
            return [feature.strip() for feature in obj.features.split('\n') if feature.strip()]
        return []


class ProjectDetailListSerializer(serializers.ModelSerializer):
    """Lighter serializer for project list views."""
    
    technologies_list = serializers.SerializerMethodField()
    
    class Meta:
        model = ProjectDetail
        fields = ['id', 'slug_name', 'title', 'description', 'thumbnail', 'github_link', 
                  'demo_link', 'technologies_list', 'views_count']
    
    def get_technologies_list(self, obj):
        if obj.technologies:
            return [tech.strip() for tech in obj.technologies.split(',') if tech.strip()]
        return []


class CertificateSerializer(serializers.ModelSerializer):
    """Serializer for certifications."""
    
    class Meta:
        model = Certificate
        fields = ['id', 'title', 'issuer', 'category', 'preview_image', 'download_url', 'verification_link', 'created_at']
        read_only_fields = ['id', 'created_at']


class ResumeDownloadSerializer(serializers.ModelSerializer):
    """Serializer for resume download tracking."""
    
    class Meta:
        model = ResumeDownload
        fields = ['id', 'resume_type', 'ip_address', 'timestamp']
        read_only_fields = ['id', 'timestamp']
