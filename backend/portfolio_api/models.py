from django.db import models
from django.utils.text import slugify

class ContactMessage(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=250)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Message from {self.name} - {self.subject}"


class VisitorLog(models.Model):
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    session_id = models.CharField(max_length=255, null=True, blank=True)
    url = models.CharField(max_length=500, null=True, blank=True)
    user_agent = models.TextField(null=True, blank=True)
    device_type = models.CharField(max_length=50, default="Desktop")
    browser_type = models.CharField(max_length=50, default="Chrome")
    country = models.CharField(max_length=100, default="India")
    city = models.CharField(max_length=100, default="Ahmedabad")
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']

    def __str__(self):
        return f"Visitor from {self.country} on {self.timestamp.strftime('%Y-%m-%d %H:%M')}"


class BlogPost(models.Model):
    STATUS_CHOICES = (
        ('draft', 'Draft'),
        ('published', 'Published'),
    )
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True, blank=True)
    summary = models.TextField(help_text="Short abstract of the post.")
    content = models.TextField()
    category = models.CharField(max_length=100, default="Python")
    tags = models.CharField(max_length=255, help_text="Comma-separated tags.")
    image_url = models.CharField(max_length=500, blank=True, default="https://images.unsplash.com/photo-1515879218367-8466d910aaa4?q=80&w=800")
    views_count = models.IntegerField(default=0)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='published')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class BlogComment(models.Model):
    post = models.ForeignKey(BlogPost, on_delete=models.CASCADE, related_name='comments')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"Comment by {self.name} on {self.post.title}"


class ProjectDetail(models.Model):
    slug_name = models.CharField(max_length=100, unique=True, help_text="Short slug e.g. dreamland-travels")
    title = models.CharField(max_length=255)
    description = models.TextField()
    thumbnail = models.CharField(max_length=500, blank=True, default="https://images.unsplash.com/photo-1488646953014-85cb44e25828?q=80&w=800")
    github_link = models.CharField(max_length=500, default="https://github.com/dhyan2309")
    demo_link = models.CharField(max_length=500, blank=True, default="#")
    technologies = models.CharField(max_length=255, help_text="Comma-separated list of tech.")
    features = models.TextField(help_text="Bullet points separated by newlines.")
    challenges = models.TextField(help_text="Challenges faced during development.")
    solutions = models.TextField(help_text="Solutions implemented.")
    views_count = models.IntegerField(default=0)

    def __str__(self):
        return self.title


class Certificate(models.Model):
    title = models.CharField(max_length=255)
    issuer = models.CharField(max_length=150)
    category = models.CharField(max_length=100, default="Java") # e.g. Java, Python, Web Dev, Tools
    preview_image = models.CharField(max_length=500, blank=True, default="https://images.unsplash.com/photo-1589330694653-ded6df53f6ee?q=80&w=400")
    download_url = models.CharField(max_length=500, blank=True, default="#")
    verification_link = models.CharField(max_length=500, blank=True, default="#")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} by {self.issuer}"


class ResumeDownload(models.Model):
    resume_type = models.CharField(max_length=50, help_text="ats, portfolio")
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.resume_type.upper()} downloaded at {self.timestamp}"
