# Portfolio Project - Complete Setup Guide

A professional Django portfolio with REST API, blog, projects gallery, and analytics dashboard.

---

## 📋 Table of Contents

1. [Prerequisites](#prerequisites)
2. [Local Development Setup](#local-development-setup)
3. [Database Seeding](#database-seeding)
4. [Running the Application](#running-the-application)
5. [API Documentation](#api-documentation)
6. [Environment Configuration](#environment-configuration)
7. [Deployment](#deployment)

---

## Prerequisites

- **Python 3.9+**
- **pip** (Python package manager)
- **Git**
- **Virtual Environment** (recommended)

### Check Versions
```bash
python --version
pip --version
git --version
```

---

## Local Development Setup

### 1. Clone or Extract the Repository
```bash
# Navigate to your project directory
cd pot/backend
```

### 2. Create Virtual Environment
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

**Key Dependencies:**
- `django` - Web framework
- `djangorestframework` - REST API
- `django-cors-headers` - Cross-origin requests
- `django-filter` - Advanced filtering
- `requests` - HTTP library
- `python-dotenv` - Environment variables
- `gunicorn` - Production server
- `whitenoise` - Static file serving

### 4. Create `.env` File

Create `backend/.env`:
```env
# Django Configuration
DJANGO_SECRET_KEY=your-secret-key-change-this-in-production
DJANGO_DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database (default is SQLite, change if needed)
# DATABASE_URL=postgresql://user:password@localhost/portfolio

# Email Settings (Gmail example)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-specific-password
DEFAULT_FROM_EMAIL=your-email@gmail.com

# Optional API Keys
GITHUB_API_TOKEN=your-github-personal-access-token
GEMINI_API_KEY=your-google-gemini-api-key
RECAPTCHA_SECRET_KEY=your-recaptcha-secret-key
```

### 5. Run Migrations
```bash
python manage.py migrate
```

---

## Database Seeding

### Seed Sample Data
```bash
python manage.py seed_portfolio
```

This will populate your database with:
- ✨ 4 Featured Projects (Dreamland Travels, Gym Management, API Hub, Analytics Dashboard)
- 🎓 6 Certifications
- 📝 5 Blog Posts
- Sample data structures for comments, contact messages, etc.

### Create Admin User (Superuser)
```bash
python manage.py createsuperuser
```

Follow prompts to create admin credentials:
```
Username: admin
Email: admin@example.com
Password: ••••••••
```

---

## Running the Application

### Development Server
```bash
# Start Django development server
python manage.py runserver

# Access at: http://localhost:8000
```

### Test API Endpoints
```bash
# Get all blog posts
curl http://localhost:8000/api/blog-posts/

# Get all projects
curl http://localhost:8000/api/projects/

# Get certificates
curl http://localhost:8000/api/certificates/
```

### Access Admin Dashboard
1. Navigate to: `http://localhost:8000/admin`
2. Login with your superuser credentials
3. Manage projects, blog posts, certificates, and view contact messages

---

## API Documentation

Complete API documentation is in `backend/API_DOCUMENTATION.md`

### Quick API Examples

**Get All Blog Posts:**
```bash
curl -X GET http://localhost:8000/api/blog-posts/
```

**Get Specific Project:**
```bash
curl -X GET http://localhost:8000/api/projects/dreamland-travels/
```

**Submit Contact Form:**
```bash
curl -X POST http://localhost:8000/api/contacts/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Your Name",
    "email": "your@email.com",
    "subject": "Project Inquiry",
    "message": "I am interested in discussing..."
  }'
```

### API Base URL
```
http://localhost:8000/api/
```

### Available Endpoints
- **Blog**: `/api/blog-posts/`, `/api/blog-comments/`
- **Projects**: `/api/projects/`
- **Certificates**: `/api/certificates/`
- **Contact**: `/api/contacts/`
- **Analytics**: `/api/visitors/`, `/api/resume-downloads/`

---

## Environment Configuration

### Production Settings (.env)

```env
# Production Security
DJANGO_SECRET_KEY=your-strong-secret-key-here
DJANGO_DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com

# Database (use PostgreSQL for production)
DATABASE_URL=postgresql://user:password@db-host:5432/portfolio_db

# Email
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password

# API Keys
GITHUB_API_TOKEN=your-token
GEMINI_API_KEY=your-key
```

### Important Security Notes

⚠️ **Never commit `.env` to version control**

✅ **Do use `.env` for:**
- API keys
- Database credentials
- Email passwords
- Secret keys

---

## Deployment

### Option 1: Render (Recommended for Beginners)

1. **Push to GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/yourusername/your-repo.git
   git push -u origin main
   ```

2. **Create Render Account:** https://render.com

3. **Connect GitHub Repository:**
   - New → Web Service
   - Connect your repository
   - Select branch

4. **Configure Build:**
   - Build Command: `pip install -r requirements.txt && python manage.py migrate`
   - Start Command: `gunicorn config.wsgi:application`

5. **Add Environment Variables:**
   - Set all `.env` variables in Render dashboard

### Option 2: Railway

1. **Connect GitHub:** https://railway.app

2. **Create New Project:**
   - Deploy from GitHub
   - Select your repository

3. **Configure:**
   - Add `Procfile` in root:
     ```
     web: gunicorn config.wsgi
     worker: python manage.py rqworker default
     ```
   - Set environment variables

### Option 3: Heroku

```bash
# Login to Heroku
heroku login

# Create app
heroku create your-app-name

# Set environment variables
heroku config:set DJANGO_SECRET_KEY=your-secret-key

# Deploy
git push heroku main

# Run migrations
heroku run python manage.py migrate
```

### Option 4: Docker Deployment

**Dockerfile:**
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]
```

**Deploy:**
```bash
docker build -t portfolio .
docker run -p 8000:8000 portfolio
```

---

## Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'django'`
**Solution:** Activate virtual environment and reinstall:
```bash
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### Issue: `No such table: portfolio_api_blogpost`
**Solution:** Run migrations:
```bash
python manage.py migrate
```

### Issue: Database is empty after migration
**Solution:** Seed the database:
```bash
python manage.py seed_portfolio
```

### Issue: Email not sending
**Solution:** 
- Check `.env` email configuration
- For Gmail, use App-specific password (not regular password)
- Enable "Less secure apps" if using regular Gmail password

### Issue: Static files not loading in production
**Solution:**
- Collect static files: `python manage.py collectstatic --noinput`
- Ensure `STATIC_ROOT` is configured correctly

---

## Project Structure

```
pot/
├── backend/
│   ├── config/              # Django settings & URLs
│   ├── portfolio_api/        # Main app
│   │   ├── models.py        # Database models
│   │   ├── serializers.py   # DRF serializers
│   │   ├── drf_views.py     # REST API views
│   │   ├── views.py         # Legacy views
│   │   ├── admin.py         # Admin configuration
│   │   └── urls.py          # URL routing
│   ├── manage.py            # Django management
│   ├── requirements.txt     # Dependencies
│   ├── seed.py              # Data seeding script
│   └── db.sqlite3           # SQLite database
├── css/                     # Stylesheets
├── js/                      # JavaScript files
├── index.html               # Homepage
├── blog_list.html           # Blog list page
├── blog_detail.html         # Blog detail page
├── dashboard.html           # Analytics dashboard
└── .gitignore              # Git ignore rules
```

---

## Next Steps

1. ✅ **Setup complete** - Run the development server
2. 📝 **Add content** - Use admin panel to add projects and blog posts
3. 🎨 **Customize frontend** - Update HTML/CSS templates
4. 🚀 **Deploy** - Choose your hosting platform
5. 📊 **Monitor analytics** - Track visitors and engagement

---

## Support & Resources

- **Django Documentation:** https://docs.djangoproject.com
- **Django REST Framework:** https://www.django-rest-framework.org
- **Contact:** gp262099@gmail.com

---

**Last Updated:** July 2026
