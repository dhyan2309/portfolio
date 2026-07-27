from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.views.static import serve
import os
from portfolio_api import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home_view, name='home'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('blog/', views.blog_list_view, name='blog_list'),
    path('blog/<slug:slug>/', views.blog_detail_view, name='blog_detail'),
    path('sitemap.xml', views.sitemap_view, name='sitemap'),
    path('robots.txt', views.robots_txt_view, name='robots_txt'),
    path('api/', include('portfolio_api.urls')),
]

# Serve relative path static structures directly via Django wrapper views for dual local/server browser run path compatibility!
urlpatterns += [
    path('css/<path:path>', serve, {'document_root': os.path.join(settings.BASE_DIR.parent, 'css')}),
    path('js/<path:path>', serve, {'document_root': os.path.join(settings.BASE_DIR.parent, 'js')}),
    path('assets/<path:path>', serve, {'document_root': os.path.join(settings.BASE_DIR.parent, 'assets')}),
]
