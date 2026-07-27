from django.contrib import admin
from .models import (
    ContactMessage, VisitorLog, BlogPost, BlogComment,
    ProjectDetail, Certificate, ResumeDownload
)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'is_read', 'created_at')
    list_filter = ('is_read', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('created_at',)
    actions = ['mark_as_read', 'mark_as_unread']

    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True)
    mark_as_read.short_description = "Mark selected messages as read"

    def mark_as_unread(self, request, queryset):
        queryset.update(is_read=False)
    mark_as_unread.short_description = "Mark selected messages as unread"


@admin.register(VisitorLog)
class VisitorLogAdmin(admin.ModelAdmin):
    list_display = ('ip_address', 'device_type', 'browser_type', 'country', 'url', 'timestamp')
    list_filter = ('device_type', 'browser_type', 'country', 'timestamp')
    search_fields = ('ip_address', 'url', 'session_id')
    readonly_fields = ('ip_address', 'session_id', 'timestamp', 'user_agent')


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'status', 'views_count', 'created_at')
    list_filter = ('status', 'category', 'created_at')
    search_fields = ('title', 'content', 'tags')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('slug', 'views_count', 'created_at', 'updated_at')
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'category')
        }),
        ('Content', {
            'fields': ('summary', 'content', 'image_url')
        }),
        ('Metadata', {
            'fields': ('tags', 'status', 'views_count', 'created_at', 'updated_at')
        }),
    )


@admin.register(BlogComment)
class BlogCommentAdmin(admin.ModelAdmin):
    list_display = ('name', 'post', 'email', 'created_at')
    list_filter = ('created_at', 'post')
    search_fields = ('name', 'email', 'content')
    readonly_fields = ('created_at',)


@admin.register(ProjectDetail)
class ProjectDetailAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug_name', 'views_count')
    list_filter = ('views_count',)
    search_fields = ('title', 'description', 'technologies')
    prepopulated_fields = {'slug_name': ('title',)}
    readonly_fields = ('views_count',)
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug_name', 'description', 'thumbnail')
        }),
        ('Links', {
            'fields': ('github_link', 'demo_link')
        }),
        ('Details', {
            'fields': ('technologies', 'features', 'challenges', 'solutions')
        }),
        ('Analytics', {
            'fields': ('views_count',)
        }),
    )


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ('title', 'issuer', 'category', 'created_at')
    list_filter = ('category', 'created_at')
    search_fields = ('title', 'issuer', 'category')
    readonly_fields = ('created_at',)
    fieldsets = (
        ('Certification Details', {
            'fields': ('title', 'issuer', 'category', 'preview_image')
        }),
        ('Links', {
            'fields': ('download_url', 'verification_link')
        }),
        ('Metadata', {
            'fields': ('created_at',)
        }),
    )


@admin.register(ResumeDownload)
class ResumeDownloadAdmin(admin.ModelAdmin):
    list_display = ('resume_type', 'ip_address', 'timestamp')
    list_filter = ('resume_type', 'timestamp')
    search_fields = ('ip_address',)
    readonly_fields = ('resume_type', 'ip_address', 'user_agent', 'timestamp')

