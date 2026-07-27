# Deploy Django Portfolio to Vercel

Complete guide to deploy your Django REST API portfolio on Vercel.

---

## 🚀 Prerequisites

- GitHub repository with your code (✅ Already done)
- Vercel account (https://vercel.com)
- Python 3.9+

---

## 📋 Step-by-Step Deployment

### 1. **Create Vercel Configuration File**

Create `vercel.json` in your project root:

```json
{
  "version": 2,
  "builds": [
    {
      "src": "backend/manage.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "backend/wsgi.py"
    }
  ],
  "env": {
    "DJANGO_SETTINGS_MODULE": "config.settings",
    "PYTHONUNBUFFERED": "1"
  }
}
```

### 2. **Create WSGI Configuration for Vercel**

Create `backend/wsgi_vercel.py`:

```python
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

application = get_wsgi_application()
```

### 3. **Update settings.py for Production**

Add to `backend/config/settings.py`:

```python
# Vercel Deployment Settings
if os.environ.get('VERCEL'):
    DEBUG = False
    ALLOWED_HOSTS = ['*.vercel.app', 'localhost', '127.0.0.1']
    
    # Database Configuration for Vercel
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': '/tmp/db.sqlite3',  # Vercel temp storage
        }
    }
    
    # Static files
    STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
    STATIC_URL = '/static/'
    
    # Security
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
```

### 4. **Update requirements.txt**

Ensure these are included:

```
django>=5.0,<5.1
djangorestframework>=3.14.0
django-cors-headers>=4.0.0
django-filter>=24.1
gunicorn>=21.2.0
whitenoise>=6.5.0
requests>=2.31.0
python-dotenv>=1.0.1
```

### 5. **Create .env.production**

```env
DJANGO_SECRET_KEY=your-production-secret-key-here
DJANGO_DEBUG=False
ALLOWED_HOSTS=your-vercel-domain.vercel.app
VERCEL=1

# GitHub Integration (Optional)
GITHUB_API_TOKEN=your-github-token

# Email (Optional)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

### 6. **Deploy to Vercel**

**Option A: Via Vercel CLI**

```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel
```

**Option B: Via GitHub (Recommended)**

1. Go to https://vercel.com
2. Click "New Project"
3. Import your GitHub repository
4. Select the root directory (not `/backend`)
5. Add environment variables from `.env.production`
6. Click "Deploy"

---

## 🔧 Vercel Environment Variables

Set these in Vercel Dashboard → Settings → Environment Variables:

```
DJANGO_SECRET_KEY = (generate random)
DJANGO_DEBUG = False
ALLOWED_HOSTS = your-domain.vercel.app
VERCEL = 1
GITHUB_API_TOKEN = (optional)
```

---

## 📡 API Endpoints on Vercel

After deployment, your API will be available at:

```
https://your-project.vercel.app/api/

Examples:
• https://your-project.vercel.app/api/projects/
• https://your-project.vercel.app/api/blog-posts/
• https://your-project.vercel.app/api/github-live/all/
```

---

## ⚠️ Important Notes

### Database Limitations
- Vercel uses ephemeral filesystem
- SQLite database will reset on redeployment
- **Solution**: Use PostgreSQL or another cloud database

### Recommended Production Database

**Option 1: PostgreSQL (Recommended)**

```python
# In settings.py
import dj_database_url

DATABASES = {
    'default': dj_database_url.config(
        default=os.environ.get('DATABASE_URL'),
        conn_max_age=600
    )
}
```

```bash
# Add to requirements.txt
psycopg2-binary>=2.9.0
dj-database-url>=1.0.0
```

**Option 2: Use Render PostgreSQL**

1. Go to https://render.com
2. Create PostgreSQL database
3. Copy connection string to `DATABASE_URL` in Vercel

**Option 3: Use Neon PostgreSQL**

1. Go to https://console.neon.tech
2. Create database
3. Copy connection string

### Static Files
- Served via Vercel's CDN
- No additional configuration needed

---

## 🚀 Quick Deployment Checklist

- [ ] Create `vercel.json`
- [ ] Create `backend/wsgi_vercel.py`
- [ ] Update `settings.py` for production
- [ ] Update `requirements.txt`
- [ ] Push to GitHub
- [ ] Create Vercel account
- [ ] Connect GitHub repository
- [ ] Set environment variables
- [ ] Deploy
- [ ] Test API endpoints

---

## 🧪 Test Deployment

After deployment:

```bash
# Test API
curl https://your-project.vercel.app/api/projects/

# Check health
curl https://your-project.vercel.app/api/blog-posts/

# Test GitHub integration
curl https://your-project.vercel.app/api/github-live/all/
```

---

## 📊 Vercel Features for Your Project

### ✅ Included
- Automatic HTTPS
- Global CDN
- Serverless functions
- Environment variables
- Git integration
- Automatic deployments
- Analytics dashboard

### ⚠️ Limitations
- Ephemeral filesystem (database resets)
- Max execution time: 60 seconds (Pro) / 10 seconds (Free)
- Cold starts on serverless

---

## 🔄 Continuous Deployment

With GitHub integration:

```
1. Push code to GitHub
2. Vercel automatically detects changes
3. Runs build command
4. Deploys to production
5. API updates instantly
```

---

## 🐛 Troubleshooting

### Issue: "Module not found"
**Solution**: Add missing modules to `requirements.txt`

### Issue: "Database error"
**Solution**: Use PostgreSQL instead of SQLite

### Issue: "Static files not loading"
**Solution**: Run `python manage.py collectstatic`

### Issue: "Timeout error"
**Solution**: Optimize database queries, use caching

---

## 📱 Frontend Integration

Your frontend can now call:

```javascript
const API_URL = 'https://your-project.vercel.app/api';

// Get projects
fetch(`${API_URL}/projects/`)
  .then(r => r.json())
  .then(data => console.log(data));

// Get GitHub live repos
fetch(`${API_URL}/github-live/all/`)
  .then(r => r.json())
  .then(data => console.log(data));
```

---

## 🎯 Production Checklist

- [ ] Use strong `DJANGO_SECRET_KEY`
- [ ] Set `DEBUG = False`
- [ ] Configure proper database
- [ ] Set up CORS properly
- [ ] Enable HTTPS
- [ ] Add rate limiting
- [ ] Set up monitoring
- [ ] Configure backups
- [ ] Test all endpoints
- [ ] Set up error logging

---

## 📞 Support

For deployment issues:
- Vercel Docs: https://vercel.com/docs
- Django Docs: https://docs.djangoproject.com
- Email: gp262099@gmail.com

---

## Alternative Hosting Options

### 1. **Railway**
- Better for Python/Django
- PostgreSQL included
- Simple deployment

### 2. **Render**
- Great Django support
- Free tier available
- PostgreSQL included

### 3. **Heroku**
- Traditional choice
- Easy deployment
- Hobby tier no longer free

### 4. **PythonAnywhere**
- Beginner-friendly
- Python-specific
- Free tier available

---

## ✨ Next Steps

1. Set up `vercel.json`
2. Configure environment variables
3. Push to GitHub
4. Deploy on Vercel
5. Test all API endpoints
6. Monitor performance

---

**Created:** July 27, 2026
**Status:** Ready for Production
