# GitHub Real Data Integration - Complete Guide

Automatically populate your portfolio with real GitHub data including projects, repositories, and contribution statistics.

---

## ✅ What Was Added

### 1. GitHub Integration Module
**File:** `backend/portfolio_api/github_integration.py`

- GitHubAPI class for fetching real GitHub data
- Profile information (name, bio, followers, repos)
- Repository listing with stars, forks, languages
- Contribution tracking
- Caching for performance

### 2. GitHub API Endpoints
**Via:** Django REST Framework

6 new API endpoints for real-time GitHub data:

```
/api/github/profile/          - Get GitHub profile
/api/github/repositories/     - List all repositories
/api/github/stats/            - Comprehensive statistics
/api/github/contribution_card/- Formatted contribution data
/api/github/languages/        - All programming languages
/api/github/activity/         - Recent activity status
```

### 3. Database Seeding Command
**File:** `backend/portfolio_api/management/commands/seed_github_projects.py`

Populate portfolio_api_projectdetail table with real GitHub projects:

```bash
python manage.py seed_github_projects --username dhyan2309
```

### 4. Documentation
**File:** `backend/GITHUB_INTEGRATION.md`

Complete reference for GitHub API endpoints and usage.

---

## 🚀 Quick Start

### 1. Fetch and Seed Your Real GitHub Projects

```bash
cd backend
python manage.py seed_github_projects --username dhyan2309
```

**What it does:**
- ✅ Fetches all your GitHub repositories
- ✅ Creates ProjectDetail entries
- ✅ Includes real languages and descriptions
- ✅ Links to GitHub repositories

### 2. Check the Data

```bash
python verify_data.py
```

Output shows:
- Total projects loaded
- Project names and view counts
- Certificates, blog posts, messages

### 3. Start the Server

```bash
python manage.py runserver
```

### 4. Test the GitHub API

**In your browser:**

Get your GitHub stats:
```
http://localhost:8000/api/github/stats/?username=dhyan2309
```

Get your repositories:
```
http://localhost:8000/api/github/repositories/?username=dhyan2309&per_page=5
```

Get contribution card:
```
http://localhost:8000/api/github/contribution_card/?username=dhyan2309
```

---

## 📡 API Endpoints Reference

### 1. Profile
```http
GET /api/github/profile/?username=dhyan2309
```
Returns: Name, bio, followers, location, twitter, repos count

### 2. Repositories
```http
GET /api/github/repositories/?username=dhyan2309&sort=updated&per_page=10
```
Returns: Repository list with stars, forks, languages, URLs

### 3. Statistics
```http
GET /api/github/stats/?username=dhyan2309
```
Returns: Total stars, forks, top languages, recent repos

### 4. Contribution Card
```http
GET /api/github/contribution_card/?username=dhyan2309
```
Returns: Formatted card with profile, stats, languages, repos

### 5. Languages
```http
GET /api/github/languages/?username=dhyan2309
```
Returns: All languages used across repositories

### 6. Activity
```http
GET /api/github/activity/?username=dhyan2309
```
Returns: Last activity date, days since activity, is_active status

---

## 🔧 Optional: Add GitHub API Token

For higher rate limits (5,000 req/hour instead of 60):

1. Go to https://github.com/settings/tokens
2. Click "Generate new token"
3. Select `public_repo` scope
4. Copy the token

Add to `backend/.env`:
```env
GITHUB_API_TOKEN=ghp_your_personal_access_token
```

---

## 📊 Current Database Status

**Your Portfolio:**
- 📦 10 Real GitHub Projects (from dhyan2309)
- 🎓 0 Certificates (add via admin or seeding)
- 📝 0 Blog Posts (add via admin or seeding)
- 💬 7 Contact Messages

**Your GitHub:**
- Repository: FITNESSMASTER1
- Repository: task-3-Third-Party-API-Integration-REST-APIWebhook-
- Repository: task-2-Custom-Dashboard
- Repository: TASK-1-Custom-AI-Automation-Workflow
- Repository: dreamland-destinations
- And 5 more...

---

## 💻 Example Usage

### Python
```python
from portfolio_api.github_integration import GitHubAPI

github = GitHubAPI('dhyan2309')

# Get profile
profile = github.get_user_profile()
print(f"Name: {profile['name']}")
print(f"Repos: {profile['public_repos']}")
print(f"Followers: {profile['followers']}")

# Get repositories
repos = github.get_repositories(per_page=10)
for repo in repos:
    print(f"{repo['name']} - ⭐ {repo['stars']}")

# Get statistics
stats = github.get_github_stats()
print(f"Total Stars: {stats['total_stars']}")
```

### JavaScript/React
```javascript
// Fetch GitHub stats
fetch('/api/github/stats/?username=dhyan2309')
  .then(res => res.json())
  .then(data => {
    console.log('Profile:', data.data.profile.name);
    console.log('Repos:', data.data.total_repositories);
    console.log('Stars:', data.data.total_stars);
  });
```

### cURL
```bash
# Get GitHub profile
curl http://localhost:8000/api/github/profile/?username=dhyan2309

# Get repositories
curl http://localhost:8000/api/github/repositories/?username=dhyan2309

# Get stats
curl http://localhost:8000/api/github/stats/?username=dhyan2309
```

---

## 🎯 What's Next

1. **Display GitHub data in frontend:**
   - Add GitHub profile card to homepage
   - List projects from API
   - Show contribution statistics

2. **Add more data:**
   - `python manage.py seed_portfolio` - Add sample blog posts
   - Use admin panel to add certifications
   - Accept contact form submissions

3. **Customize:**
   - Edit project descriptions
   - Add project images
   - Create blog posts about projects

4. **Deploy:**
   - Push to GitHub
   - Deploy to Render/Railway/Heroku
   - Configure GitHub token for production

---

## 🐛 Troubleshooting

### Issue: "No repositories found"
**Solution:** Verify username and ensure repositories are public

### Issue: "API rate limit exceeded"
**Solution:** Add GitHub API token to `.env`

### Issue: Missing language data
**Explanation:** GitHub API returns null for some repos, seeder uses "Python" as fallback

### Issue: Projects not appearing in API
**Solution:** 
1. Run migrations: `python manage.py migrate`
2. Seed data: `python manage.py seed_github_projects`
3. Check database: `python verify_data.py`

---

## 📁 Files Added/Modified

### New Files
- `backend/portfolio_api/github_integration.py` - GitHub integration module
- `backend/portfolio_api/management/commands/seed_github_projects.py` - Seeding command
- `backend/GITHUB_INTEGRATION.md` - API documentation
- `backend/test_github.py` - Integration tests
- `backend/verify_data.py` - Database verification
- `GITHUB_REAL_DATA_GUIDE.md` - This file

### Modified Files
- `backend/portfolio_api/drf_views.py` - Added GitHubStatsViewSet
- `backend/portfolio_api/urls.py` - Added GitHub router

---

## 🔐 Security Notes

- ✅ GitHub API token is optional
- ✅ Only public data is fetched
- ✅ Token stored safely in `.env` (not committed)
- ✅ Rate limiting applies without token
- ✅ API endpoints are public (no auth required)

---

## 📈 Performance

- **Caching:** All data cached for 1 hour
- **Rate Limiting:** 60 req/hour without token, 5,000 with token
- **Database:** Direct queries for seeded projects
- **API:** Real-time GitHub data when endpoint called

---

## 💡 Tips

1. **Update projects regularly:**
   ```bash
   python manage.py seed_github_projects --username dhyan2309
   ```

2. **View real-time data:**
   - Use `/api/github/stats/` for always-fresh data
   - Caching prevents excessive API calls

3. **Combine with other data:**
   - Mix GitHub projects with custom portfolio projects
   - Use admin panel to enhance project descriptions

4. **Monitor activity:**
   - Use `/api/github/activity/` to check last push
   - Show "Active" badge on portfolio if recently committed

---

## 📞 Support

For issues or questions:
- Email: gp262099@gmail.com
- GitHub: https://github.com/dhyan2309

---

## ✨ You're All Set!

Your portfolio now has:
- ✅ Real GitHub data integration
- ✅ 10 GitHub projects automatically loaded
- ✅ REST API for GitHub statistics
- ✅ Caching for performance
- ✅ Production-ready code

**Next step:** Start the server and explore the API!

```bash
cd backend
python manage.py runserver
```

Then visit: http://localhost:8000/api/github/stats/

---

**Created:** July 27, 2026  
**Last Updated:** July 27, 2026
