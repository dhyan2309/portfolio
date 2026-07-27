# GitHub Integration Documentation

Integrate your real GitHub projects, statistics, and contribution data into your portfolio API.

---

## 🚀 Features

- ✅ Fetch real GitHub profile data
- ✅ Display repositories with stars and forks
- ✅ Track programming languages
- ✅ Monitor contribution activity
- ✅ Generate contribution cards
- ✅ Auto-populate portfolio with real projects

---

## 📡 API Endpoints

### 1. GitHub Profile

Get your GitHub profile information:

```http
GET /api/github/profile/?username=dhyan2309
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "login": "dhyan2309",
    "name": "ghanshyam2309",
    "bio": "Computer Engineering Student | Full Stack Developer",
    "avatar_url": "https://avatars.githubusercontent.com/u/...",
    "profile_url": "https://github.com/dhyan2309",
    "public_repos": 10,
    "followers": 0,
    "following": 5,
    "location": "ahmedabad",
    "blog": "portfolio.com",
    "twitter": "your_twitter"
  }
}
```

### 2. Repositories

List all repositories:

```http
GET /api/github/repositories/?username=dhyan2309&sort=updated&per_page=10
```

**Query Parameters:**
- `username` - GitHub username (default: dhyan2309)
- `sort` - Sort by: `updated`, `stars`, `forks` (default: updated)
- `per_page` - Number of repos to fetch (default: 10, max: 100)

**Response:**
```json
{
  "status": "success",
  "count": 10,
  "data": [
    {
      "id": 123456,
      "name": "project-name",
      "description": "Project description",
      "url": "https://github.com/dhyan2309/project-name",
      "stars": 5,
      "forks": 2,
      "language": "Python",
      "topics": ["django", "rest-api"],
      "updated_at": "2026-07-27T10:30:00Z",
      "is_fork": false
    }
  ]
}
```

### 3. GitHub Statistics

Get comprehensive statistics:

```http
GET /api/github/stats/?username=dhyan2309
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "profile": { ... },
    "total_repositories": 10,
    "total_stars": 15,
    "total_forks": 5,
    "top_languages": [
      ["Python", 8],
      ["JavaScript", 4],
      ["HTML", 3]
    ],
    "repositories": [ ... ]
  }
}
```

### 4. Contribution Card

Get formatted contribution card data:

```http
GET /api/github/contribution_card/?username=dhyan2309
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "username": "dhyan2309",
    "name": "ghanshyam2309",
    "avatar": "https://avatars.githubusercontent.com/u/...",
    "bio": "...",
    "profile_url": "https://github.com/dhyan2309",
    "location": "ahmedabad",
    "stats": {
      "repos": 10,
      "followers": 0,
      "following": 5,
      "stars": 15,
      "forks": 5
    },
    "top_languages": [
      {"name": "Python", "count": 8},
      {"name": "JavaScript", "count": 4}
    ],
    "recent_repos": [ ... ]
  }
}
```

### 5. Programming Languages

Get all languages used:

```http
GET /api/github/languages/?username=dhyan2309
```

**Response:**
```json
{
  "status": "success",
  "data": [
    {"name": "Python", "count": 8},
    {"name": "JavaScript", "count": 4},
    {"name": "HTML", "count": 3},
    {"name": "CSS", "count": 2}
  ]
}
```

### 6. Activity Status

Check recent activity:

```http
GET /api/github/activity/?username=dhyan2309
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "last_activity": "2026-07-27T10:30:00Z",
    "days_since_activity": 2,
    "is_active": true
  }
}
```

---

## 🛠️ Setup

### 1. Optional: Add GitHub API Token

For higher rate limits, add your GitHub personal access token to `.env`:

```env
GITHUB_API_TOKEN=ghp_your_personal_access_token_here
```

**To create a token:**
1. Go to https://github.com/settings/tokens
2. Click "Generate new token"
3. Select `public_repo` scope
4. Copy and add to `.env`

### 2. Seed Database with Real GitHub Projects

```bash
python manage.py seed_github_projects --username dhyan2309
```

This will:
- ✅ Fetch all your repositories from GitHub
- ✅ Create ProjectDetail entries for each repo
- ✅ Include real description, languages, and GitHub links
- ✅ Keep existing data and update changed repos

---

## 📝 Python Usage

### Using the GitHub Integration Module

```python
from portfolio_api.github_integration import GitHubAPI, get_github_contribution_card

# Create API instance
github = GitHubAPI('dhyan2309', token='optional_github_token')

# Get profile
profile = github.get_user_profile()
print(f"Name: {profile['name']}")
print(f"Followers: {profile['followers']}")

# Get repositories
repos = github.get_repositories(sort='updated', per_page=10)
for repo in repos:
    print(f"{repo['name']} - ⭐ {repo['stars']}")

# Get stats
stats = github.get_github_stats()
print(f"Total Stars: {stats['total_stars']}")
print(f"Top Languages: {stats['top_languages']}")

# Get contribution card
card = get_github_contribution_card('dhyan2309')
print(f"Username: {card['username']}")
```

---

## 🔄 Caching

All GitHub data is cached for **1 hour** to reduce API calls:

```python
from django.core.cache import cache

# Clear cache manually if needed
cache.delete('github_user_dhyan2309')
cache.delete('github_repos_dhyan2309_updated')
cache.delete('github_stats_dhyan2309')
```

---

## 🐛 Troubleshooting

### Issue: 404 User Not Found
**Solution:** Verify the GitHub username is correct
```bash
python manage.py seed_github_projects --username correct_username
```

### Issue: API Rate Limit Exceeded
**Solution:** Add GitHub API token to `.env` for higher limits
```env
GITHUB_API_TOKEN=ghp_your_token
```

### Issue: No repositories found
**Solution:** 
1. Check username spelling
2. Ensure repositories are public
3. Check GitHub API is accessible

### Issue: Missing language data
**Solution:** Seeder uses language field with fallback to 'Python'

---

## 📊 Example Integration

### Display in HTML

```html
<div id="github-stats"></div>

<script>
  fetch('/api/github/stats/?username=dhyan2309')
    .then(res => res.json())
    .then(data => {
      document.getElementById('github-stats').innerHTML = `
        <h2>${data.data.profile.name}</h2>
        <p>Stars: ${data.data.total_stars}</p>
        <p>Followers: ${data.data.profile.followers}</p>
      `;
    });
</script>
```

### Python Django Template

```django
{% load rest_framework %}

{% url 'github-stats-stats' as github_stats_url %}

{% for repo in repos %}
  <div class="project">
    <h3>{{ repo.name }}</h3>
    <p>{{ repo.description }}</p>
    <a href="{{ repo.url }}">View on GitHub</a>
  </div>
{% endfor %}
```

---

## 🚀 Deployment Considerations

### Rate Limits

**Without Token:**
- 60 requests/hour (per IP)

**With Token:**
- 5,000 requests/hour (per user)

**Recommendation:** Use token in production

### Caching Strategy

- Cache profile: 1 hour
- Cache repositories: 1 hour
- Cache statistics: 1 hour
- Cache languages per repo: 1 hour

For high-traffic sites, increase cache times or use Redis.

---

## 📚 References

- [GitHub REST API Docs](https://docs.github.com/en/rest)
- [GitHub Personal Access Tokens](https://github.com/settings/tokens)
- [Django Caching](https://docs.djangoproject.com/en/stable/topics/cache/)

---

## 📞 Support

For issues with GitHub integration:
- Contact: gp262099@gmail.com
- GitHub: https://github.com/dhyan2309

---

**Last Updated:** July 27, 2026
