# Portfolio API Documentation

A comprehensive Django REST Framework API for a developer portfolio with blog, projects, certifications, and analytics.

## Base URL
```
http://localhost:8000/api/
```

---

## Authentication

Most endpoints allow public access. Admin endpoints require authentication:

```http
GET /api/admin-endpoint/
Authorization: Bearer <token>
```

---

## Endpoints

### 1. Blog Posts

#### List Blog Posts
```http
GET /api/blog-posts/
```

**Query Parameters:**
- `category` - Filter by category (e.g., `Django`, `Python`)
- `search` - Search in title, content, tags
- `ordering` - Order by `created_at` or `views_count`

**Response:**
```json
{
  "count": 10,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "title": "Building Scalable Django Apps",
      "slug": "building-scalable-django-apps",
      "summary": "Learn best practices...",
      "category": "Django",
      "tags_list": ["Python", "Django", "Best Practices"],
      "image_url": "https://...",
      "views_count": 245,
      "created_at": "2026-07-15T10:30:00Z",
      "comments_count": 5
    }
  ]
}
```

#### Get Blog Post Detail
```http
GET /api/blog-posts/{id}/
```

**Response includes full content and comments.**

#### Get Related Posts
```http
GET /api/blog-posts/{id}/related/
```

#### Get All Categories
```http
GET /api/blog-posts/categories/
```

#### Get All Tags
```http
GET /api/blog-posts/tags/
```

#### Create Blog Post (Admin Only)
```http
POST /api/blog-posts/
Content-Type: application/json
Authorization: Bearer <token>

{
  "title": "My New Post",
  "summary": "Short summary",
  "content": "Full content...",
  "category": "Python",
  "tags": "python,django,rest-api",
  "image_url": "https://...",
  "status": "published"
}
```

---

### 2. Projects

#### List All Projects
```http
GET /api/projects/
```

**Query Parameters:**
- `search` - Search in title, description, technologies
- `ordering` - Order by `views_count` or `title`

**Response:**
```json
{
  "count": 4,
  "results": [
    {
      "id": 1,
      "slug_name": "dreamland-travels",
      "title": "Dreamland Travels",
      "description": "Tourism booking portal...",
      "thumbnail": "https://...",
      "github_link": "https://github.com/...",
      "demo_link": "https://demo.com",
      "technologies_list": ["Python", "Django", "MySQL"],
      "views_count": 342
    }
  ]
}
```

#### Get Project Detail
```http
GET /api/projects/{slug_name}/
```

**Automatically increments view count.**

**Response:**
```json
{
  "id": 1,
  "slug_name": "dreamland-travels",
  "title": "Dreamland Travels",
  "description": "...",
  "technologies": "Python, Django, MySQL",
  "technologies_list": ["Python", "Django", "MySQL"],
  "features": "Feature 1\nFeature 2\n...",
  "features_list": ["Feature 1", "Feature 2"],
  "challenges": "...",
  "solutions": "...",
  "views_count": 343
}
```

#### Get All Technologies
```http
GET /api/projects/technologies/
```

**Response:**
```json
{
  "technologies": ["Python", "Django", "MySQL", "JavaScript", "React"]
}
```

#### Create Project (Admin Only)
```http
POST /api/projects/
Content-Type: application/json
Authorization: Bearer <token>

{
  "slug_name": "my-project",
  "title": "My Project",
  "description": "...",
  "technologies": "Python, Django",
  "features": "Feature 1\nFeature 2",
  "challenges": "...",
  "solutions": "...",
  "github_link": "https://...",
  "demo_link": "https://..."
}
```

---

### 3. Certificates

#### List All Certificates
```http
GET /api/certificates/
```

**Query Parameters:**
- `category` - Filter by category (e.g., `Python`, `Django`, `AI/ML`)
- `search` - Search in title, issuer, category

**Response:**
```json
{
  "count": 6,
  "results": [
    {
      "id": 1,
      "title": "Advanced Python for Data Science",
      "issuer": "Coursera",
      "category": "Python",
      "preview_image": "https://...",
      "download_url": "#",
      "verification_link": "https://coursera.org/verify/...",
      "created_at": "2026-01-15T00:00:00Z"
    }
  ]
}
```

#### Get Certificates by Category
```http
GET /api/certificates/by_category/
```

**Response:**
```json
{
  "Python": [...],
  "Django": [...],
  "AI/ML": [...]
}
```

#### Create Certificate (Admin Only)
```http
POST /api/certificates/
Content-Type: application/json
Authorization: Bearer <token>

{
  "title": "New Certification",
  "issuer": "Coursera",
  "category": "Python",
  "preview_image": "https://...",
  "download_url": "#",
  "verification_link": "https://..."
}
```

---

### 4. Contact Messages

#### Submit Contact Form
```http
POST /api/contacts/
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "subject": "Project Inquiry",
  "message": "I would like to discuss..."
}
```

**Response:**
```json
{
  "id": 42,
  "name": "John Doe",
  "email": "john@example.com",
  "subject": "Project Inquiry",
  "message": "...",
  "is_read": false,
  "created_at": "2026-07-15T12:30:00Z"
}
```

#### Get Unread Messages (Admin Only)
```http
GET /api/contacts/unread/
Authorization: Bearer <token>
```

#### Mark Message as Read (Admin Only)
```http
POST /api/contacts/{id}/mark_as_read/
Authorization: Bearer <token>
```

---

### 5. Blog Comments

#### Post a Comment
```http
POST /api/blog-comments/create_comment/
Content-Type: application/json

{
  "post": 1,
  "name": "Jane Doe",
  "email": "jane@example.com",
  "content": "Great article! I learned a lot."
}
```

#### Get Comments for a Post
```http
GET /api/blog-comments/?post=1
```

---

### 6. Resume Downloads

#### Log Download (Analytics)
```http
POST /api/resume-downloads/
Content-Type: application/json

{
  "resume_type": "portfolio"
}
```

**Options:** `portfolio` or `ats`

#### Get Download Stats (Admin Only)
```http
GET /api/resume-downloads/stats/
Authorization: Bearer <token>
```

**Response:**
```json
{
  "total_downloads": 45,
  "ats_downloads": 20,
  "portfolio_downloads": 25
}
```

---

### 7. Visitor Analytics

#### Get Analytics Summary (Admin Only)
```http
GET /api/visitors/summary/
Authorization: Bearer <token>
```

**Response:**
```json
{
  "total_visitors": 1234,
  "unique_countries": 42,
  "top_countries": [
    {"country": "India", "count": 456}
  ],
  "top_browsers": [...],
  "top_devices": [...]
}
```

---

## Error Responses

### 400 Bad Request
```json
{
  "error": "Invalid request data",
  "details": { ... }
}
```

### 401 Unauthorized
```json
{
  "detail": "Authentication credentials were not provided."
}
```

### 403 Forbidden
```json
{
  "detail": "You do not have permission to perform this action."
}
```

### 404 Not Found
```json
{
  "detail": "Not found."
}
```

### 500 Server Error
```json
{
  "detail": "Internal server error."
}
```

---

## Pagination

List endpoints return paginated results (20 items per page):

```json
{
  "count": 100,
  "next": "http://localhost:8000/api/blog-posts/?page=2",
  "previous": null,
  "results": [...]
}
```

---

## Filtering & Search

All list endpoints support:

- **Filtering**: `?status=published&category=Python`
- **Searching**: `?search=django`
- **Ordering**: `?ordering=-created_at` (use `-` for descending)

---

## Rate Limiting

Anonymous users: **100 requests/hour**  
Authenticated users: **1000 requests/hour**

---

## Setup & Installation

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Migrations
```bash
python manage.py migrate
```

### 3. Seed Database
```bash
python manage.py seed_portfolio
```

### 4. Create Superuser (for admin access)
```bash
python manage.py createsuperuser
```

### 5. Run Development Server
```bash
python manage.py runserver
```

---

## Environment Variables

Create a `.env` file in the backend directory:

```env
DJANGO_SECRET_KEY=your-secret-key-here
DJANGO_DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Email Configuration
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=your-email@gmail.com

# API Keys (Optional)
GITHUB_API_TOKEN=your-github-token
GEMINI_API_KEY=your-gemini-api-key
RECAPTCHA_SECRET_KEY=your-recaptcha-secret
```

---

## Testing Endpoints

### Using cURL

**Get all blog posts:**
```bash
curl -X GET http://localhost:8000/api/blog-posts/
```

**Submit contact form:**
```bash
curl -X POST http://localhost:8000/api/contacts/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test User",
    "email": "test@example.com",
    "subject": "Test",
    "message": "Hello!"
  }'
```

### Using Python Requests
```python
import requests

# Get blog posts
response = requests.get('http://localhost:8000/api/blog-posts/')
print(response.json())

# Submit contact form
data = {
    'name': 'Test User',
    'email': 'test@example.com',
    'subject': 'Test',
    'message': 'Hello!'
}
response = requests.post('http://localhost:8000/api/contacts/', json=data)
print(response.json())
```

---

## Support & Contributions

For issues or improvements, contact: **gp262099@gmail.com**

---

**Last Updated:** July 2026
