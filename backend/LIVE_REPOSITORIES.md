# Live GitHub Repositories Integration

Real-time GitHub repositories with automatic caching and live data updates.

---

## 🚀 Features

- ✅ **Real-time data** - Live GitHub repository information
- ✅ **Smart caching** - 1-hour cache for performance
- ✅ **Detailed info** - Languages, README, contributors, stats
- ✅ **Multiple views** - All, trending, recent, detailed
- ✅ **Statistics** - Language breakdown, contribution stats
- ✅ **No database dependency** - Fetches from GitHub API directly

---

## 📡 Live Repository Endpoints

### 1. All Live Repositories

Get all repositories with live data:

```http
GET /api/github-live/all/?username=dhyan2309&sort=updated&limit=20
```

**Query Parameters:**
- `username` - GitHub username (default: dhyan2309)
- `sort` - Sort by: `updated`, `stars`, `pushed` (default: updated)
- `limit` - Number of repos (default: 20, max: 100)

**Response:**
```json
{
  "status": "success",
  "count": 10,
  "data": [
    {
      "id": 123456,
      "name": "project-name",
      "full_name": "dhyan2309/project-name",
      "description": "Project description",
      "url": "https://github.com/dhyan2309/project-name",
      "homepage": "https://project.com",
      "stars": 5,
      "watchers": 3,
      "forks": 2,
      "open_issues": 1,
      "language": "Python",
      "topics": ["django", "rest-api"],
      "size": 1024,
      "updated_at": "2026-07-27T10:30:00Z",
      "pushed_at": "2026-07-27T10:30:00Z",
      "created_at": "2024-01-15T10:30:00Z",
      "is_fork": false,
      "is_private": false,
      "visibility": "public",
      "default_branch": "main",
      "archived": false,
      "ssh_url": "git@github.com:dhyan2309/project-name.git",
      "clone_url": "https://github.com/dhyan2309/project-name.git",
      "license": "MIT",
      "contributors_url": "https://api.github.com/repos/dhyan2309/project-name/contributors",
      "languages_url": "https://api.github.com/repos/dhyan2309/project-name/languages"
    }
  ]
}
```

### 2. Trending Repositories

Get most starred repositories:

```http
GET /api/github-live/trending/?username=dhyan2309&limit=5
```

**Response:**
```json
{
  "status": "success",
  "count": 5,
  "data": [
    {
      "name": "most-starred-repo",
      "stars": 25,
      ...
    }
  ]
}
```

### 3. Recently Updated

Get recently pushed repositories:

```http
GET /api/github-live/recent/?username=dhyan2309&limit=10
```

**Response includes `days_since_update` field:**
```json
{
  "status": "success",
  "count": 10,
  "data": [
    {
      "name": "recently-updated-repo",
      "days_since_update": 2,
      ...
    }
  ]
}
```

### 4. Repository Details

Get comprehensive details for a specific repository:

```http
GET /api/github-live/detail/?username=dhyan2309&repo_name=project-name
```

**Response includes:**
- Full repository info
- README content (first 500 chars)
- Language breakdown with percentages

```json
{
  "status": "success",
  "data": {
    "name": "project-name",
    "description": "...",
    "readme": "# Project Name\nThis is...",
    "languages_breakdown": {
      "Python": {
        "bytes": 5000,
        "percentage": 65.3
      },
      "JavaScript": {
        "bytes": 2000,
        "percentage": 26.0
      },
      "HTML": {
        "bytes": 700,
        "percentage": 8.7
      }
    },
    ...
  }
}
```

### 5. Language Statistics

Get language breakdown:

```http
GET /api/github-live/languages/?username=dhyan2309
```

**Response:**
```json
{
  "status": "success",
  "data": [
    {
      "name": "Python",
      "count": 8,
      "percentage": 53.3
    },
    {
      "name": "JavaScript",
      "count": 4,
      "percentage": 26.7
    },
    {
      "name": "HTML",
      "count": 3,
      "percentage": 20.0
    }
  ]
}
```

### 6. Contribution Statistics

Get overall contribution stats:

```http
GET /api/github-live/contributions/?username=dhyan2309
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "total_repos": 15,
    "total_stars": 45,
    "total_forks": 12,
    "total_watchers": 30,
    "most_starred": "project-name",
    "profile": {
      "followers": 25,
      "following": 50,
      "public_repos": 15,
      "public_gists": 3
    }
  }
}
```

---

## 🔄 Caching & Performance

- **Cache Duration:** 1 hour
- **Cache Keys:**
  - `live_repos_{username}_{sort_by}`
  - `repo_details_{username}_{repo_name}`
  - `lang_stats_{username}`
  - `contributions_{username}`
  - `trending_repos_{username}`
  - `recent_activity_{username}`

**Manual cache clearing:**
```python
from django.core.cache import cache

cache.delete('live_repos_dhyan2309_updated')
cache.delete('repo_details_dhyan2309_project-name')
cache.delete('lang_stats_dhyan2309')
```

---

## 💻 Python Usage

```python
from portfolio_api.github_live import LiveGitHubRepo

# Initialize
github = LiveGitHubRepo('dhyan2309')

# Get all repos
repos = github.get_live_repositories(sort_by='updated', limit=20)
for repo in repos:
    print(f"{repo['name']} - ⭐ {repo['stars']}")

# Get trending
trending = github.get_trending_repos(limit=5)
for repo in trending:
    print(f"{repo['name']} - ⭐ {repo['stars']}")

# Get recent activity
recent = github.get_recent_activity(limit=10)
for repo in recent:
    print(f"{repo['name']} - Updated {repo['days_since_update']} days ago")

# Get repo details
details = github.get_repo_details('project-name')
print(details['readme'])
print(details['languages_breakdown'])

# Get language stats
langs = github.get_language_stats()
for lang in langs:
    print(f"{lang['name']}: {lang['percentage']}%")

# Get contributions
contribs = github.get_user_contributions()
print(f"Total Stars: {contribs['total_stars']}")
print(f"Followers: {contribs['profile']['followers']}")
```

---

## 🌐 JavaScript/React Usage

```javascript
// Fetch all repositories
fetch('/api/github-live/all/?username=dhyan2309&limit=10')
  .then(res => res.json())
  .then(data => {
    console.log('Repos:', data.data);
    data.data.forEach(repo => {
      console.log(`${repo.name} - ⭐ ${repo.stars}`);
    });
  });

// Fetch trending
fetch('/api/github-live/trending/?username=dhyan2309&limit=5')
  .then(res => res.json())
  .then(data => console.log('Trending:', data.data));

// Fetch recent
fetch('/api/github-live/recent/?username=dhyan2309&limit=10')
  .then(res => res.json())
  .then(data => console.log('Recent:', data.data));

// Fetch repo details
fetch('/api/github-live/detail/?username=dhyan2309&repo_name=project-name')
  .then(res => res.json())
  .then(data => {
    console.log(data.data.readme);
    console.log(data.data.languages_breakdown);
  });

// Fetch language stats
fetch('/api/github-live/languages/?username=dhyan2309')
  .then(res => res.json())
  .then(data => console.log('Languages:', data.data));

// Fetch contributions
fetch('/api/github-live/contributions/?username=dhyan2309')
  .then(res => res.json())
  .then(data => {
    console.log('Total Stars:', data.data.total_stars);
    console.log('Followers:', data.data.profile.followers);
  });
```

---

## 🛠️ cURL Examples

```bash
# All repositories
curl http://localhost:8000/api/github-live/all/?username=dhyan2309

# Trending repositories
curl http://localhost:8000/api/github-live/trending/?username=dhyan2309&limit=5

# Recently updated
curl http://localhost:8000/api/github-live/recent/?username=dhyan2309&limit=10

# Repository details
curl http://localhost:8000/api/github-live/detail/?username=dhyan2309&repo_name=project-name

# Language statistics
curl http://localhost:8000/api/github-live/languages/?username=dhyan2309

# Contribution statistics
curl http://localhost:8000/api/github-live/contributions/?username=dhyan2309
```

---

## 🔐 GitHub API Token

For higher rate limits, add token to `.env`:

```env
GITHUB_API_TOKEN=ghp_your_personal_access_token
```

**Rate Limits:**
- Without token: 60 requests/hour
- With token: 5,000 requests/hour

---

## 🐛 Troubleshooting

### Issue: "User not found"
**Solution:** Verify GitHub username and that account is public

### Issue: "API rate limit exceeded"
**Solution:** Add GitHub API token to `.env`

### Issue: Missing README or language data
**Explanation:** Some repos may not have these

### Issue: Stale data
**Solution:** Cache lasts 1 hour. For fresh data, clear cache:
```python
from django.core.cache import cache
cache.delete('live_repos_dhyan2309_updated')
```

---

## 🎯 Use Cases

1. **Portfolio Display**
   ```javascript
   // Show all projects on homepage
   fetch('/api/github-live/all/?limit=10')
   ```

2. **Trending Section**
   ```javascript
   // Show 5 most starred projects
   fetch('/api/github-live/trending/?limit=5')
   ```

3. **Recent Activity**
   ```javascript
   // Show recently updated projects
   fetch('/api/github-live/recent/?limit=10')
   ```

4. **Project Details**
   ```javascript
   // Show full repo details with README
   fetch('/api/github-live/detail/?repo_name=project-name')
   ```

5. **Skills Display**
   ```javascript
   // Show language breakdown
   fetch('/api/github-live/languages/')
   ```

6. **Profile Card**
   ```javascript
   // Show contribution stats
   fetch('/api/github-live/contributions/')
   ```

---

## 📊 Data Structure

Each repository object contains:

```json
{
  "id": 12345,
  "name": "repo-name",
  "full_name": "user/repo-name",
  "description": "Description",
  "url": "GitHub URL",
  "homepage": "Project homepage",
  "stars": 10,
  "watchers": 5,
  "forks": 2,
  "open_issues": 1,
  "language": "Python",
  "topics": ["tag1", "tag2"],
  "size": 1024,
  "updated_at": "ISO datetime",
  "pushed_at": "ISO datetime",
  "created_at": "ISO datetime",
  "is_fork": false,
  "is_private": false,
  "visibility": "public",
  "default_branch": "main",
  "archived": false,
  "ssh_url": "SSH URL",
  "clone_url": "HTTPS URL",
  "license": "License name",
  "contributors_url": "API URL",
  "languages_url": "API URL"
}
```

---

## ✨ Advanced Features

### 1. Auto-Update Frontend
```javascript
// Refresh every 10 minutes
setInterval(() => {
  fetch('/api/github-live/recent/')
    .then(res => res.json())
    .then(data => updateUI(data));
}, 600000);
```

### 2. Filter by Language
```javascript
fetch('/api/github-live/all/?limit=100')
  .then(res => res.json())
  .then(data => {
    const pythonRepos = data.data.filter(r => r.language === 'Python');
    console.log(pythonRepos);
  });
```

### 3. Sort by Stars
```javascript
fetch('/api/github-live/all/?sort=stars&limit=100')
  .then(res => res.json())
  .then(data => {
    const sorted = data.data.sort((a, b) => b.stars - a.stars);
    console.log(sorted);
  });
```

---

## 📞 Support

For issues:
- Email: gp262099@gmail.com
- GitHub: https://github.com/dhyan2309

---

**Last Updated:** July 27, 2026
