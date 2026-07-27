# Portfolio Project - Quick Reference

## 🚀 Start Here (60 seconds)

```bash
# 1. Navigate to backend
cd backend

# 2. Activate virtual environment (Windows)
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run migrations
python manage.py migrate

# 5. Seed database with sample data
python manage.py seed_portfolio

# 6. Create admin user
python manage.py createsuperuser

# 7. Start development server
python manage.py runserver
```

**Access:**
- Website: http://localhost:8000
- Admin: http://localhost:8000/admin
- API: http://localhost:8000/api/

---

## 📡 API Quick Commands

### Using cURL

**Get All Projects:**
```bash
curl http://localhost:8000/api/projects/
```

**Get Specific Project:**
```bash
curl http://localhost:8000/api/projects/dreamland-travels/
```

**Get Blog Posts:**
```bash
curl http://localhost:8000/api/blog-posts/
```

**Get Certificates:**
```bash
curl http://localhost:8000/api/certificates/
```

**Submit Contact Form:**
```bash
curl -X POST http://localhost:8000/api/contacts/ \
  -H "Content-Type: application/json" \
  -d '{"name":"Test","email":"test@example.com","subject":"Hi","message":"Hello!"}'
```

### Using Python

```python
import requests

# Get projects
response = requests.get('http://localhost:8000/api/projects/')
print(response.json())

# Get blog posts
response = requests.get('http://localhost:8000/api/blog-posts/')
print(response.json())

# Submit contact form
data = {
    'name': 'Your Name',
    'email': 'your@email.com',
    'subject': 'Inquiry',
    'message': 'Message here'
}
response = requests.post('http://localhost:8000/api/contacts/', json=data)
print(response.json())
```

---

## 📚 Key Files

| File | Purpose |
|------|---------|
| `.gitignore` | Repository cleanup rules |
| `requirements.txt` | Python dependencies |
| `settings.py` | Django configuration |
| `serializers.py` | DRF data serialization |
| `drf_views.py` | REST API endpoints |
| `admin.py` | Django admin interface |
| `models.py` | Database models |
| `API_DOCUMENTATION.md` | Complete API reference |
| `SETUP_GUIDE.md` | Setup and deployment guide |

---

## 🔧 Useful Commands

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Seed database
python manage.py seed_portfolio

# Create superuser
python manage.py createsuperuser

# Run tests
python manage.py test

# Collect static files
python manage.py collectstatic --noinput

# Run development server
python manage.py runserver

# Run with different port
python manage.py runserver 8001

# Access Django shell
python manage.py shell

# Check for deployment issues
python manage.py check --deploy
```

---

## 🌐 API Endpoints Overview

### Blog
- `GET /api/blog-posts/` - List posts
- `GET /api/blog-posts/{id}/` - Post detail
- `GET /api/blog-posts/{id}/related/` - Related posts
- `GET /api/blog-posts/categories/` - All categories
- `GET /api/blog-posts/tags/` - All tags

### Projects
- `GET /api/projects/` - List projects
- `GET /api/projects/{slug}/` - Project detail
- `GET /api/projects/technologies/` - All technologies

### Certificates
- `GET /api/certificates/` - List certificates
- `GET /api/certificates/by_category/` - Grouped by category

### Contact
- `POST /api/contacts/` - Submit form
- `GET /api/contacts/unread/` - Unread messages (admin)

### Comments
- `POST /api/blog-comments/create_comment/` - Add comment
- `GET /api/blog-comments/?post={id}` - Get comments

### Analytics
- `GET /api/visitors/summary/` - Visitor stats (admin)
- `POST /api/resume-downloads/` - Log download
- `GET /api/resume-downloads/stats/` - Download stats (admin)

---

## 🔐 Environment Setup

Create `.env` file in `backend/`:

```env
DJANGO_SECRET_KEY=your-secret-key-here
DJANGO_DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Email
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-password

# Optional APIs
GITHUB_API_TOKEN=your-token
GEMINI_API_KEY=your-key
```

---

## 🚀 Deployment

### Render (1-click deploy)
1. Push to GitHub
2. Connect GitHub account to Render
3. Create Web Service from repository
4. Set environment variables
5. Deploy

### Local Docker
```bash
docker build -t portfolio .
docker run -p 8000:8000 portfolio
```

### Manual (VPS/Server)
```bash
# Install Python 3.9+
sudo apt install python3-pip

# Clone and setup
git clone your-repo
cd your-repo/backend
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_portfolio

# Run with Gunicorn
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | Activate venv: `venv\Scripts\activate` |
| `No such table` | Run migrations: `python manage.py migrate` |
| Database empty | Seed: `python manage.py seed_portfolio` |
| Email not sending | Check `.env` email config, use app-specific password |
| Static files missing | Run: `python manage.py collectstatic` |
| 404 on API | Check URLs routing in `urls.py` |
| Permission denied | Check user permissions in admin panel |

---

## 📊 Admin Panel

Access: `http://localhost:8000/admin`

**Can manage:**
- Projects (add, edit, delete)
- Blog posts (publish, archive)
- Certifications
- Contact messages
- Comments
- Analytics (view visitor logs, downloads)

---

## 📖 Documentation

- **Full API Docs:** `backend/API_DOCUMENTATION.md`
- **Setup Guide:** `SETUP_GUIDE.md`
- **Implementation Summary:** `IMPLEMENTATION_SUMMARY.md`

---

## 💡 Quick Tips

1. **Always activate virtual environment** before running commands
2. **Use `.env` file** for secrets, never commit it
3. **Seed database** after first migration for sample data
4. **Check admin panel** to manage all content
5. **Read API docs** for complete endpoint reference
6. **Test endpoints** with cURL or Postman before frontend integration

---

## 📞 Support

- Email: gp262099@gmail.com
- GitHub: github.com/dhyan2309

---

**Last Updated:** July 2026
