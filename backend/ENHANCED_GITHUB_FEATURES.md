# Enhanced GitHub Repository Features

Advanced GitHub integration with badges, contributors, releases, and portfolio summaries.

---

## 🚀 New Enhanced Endpoints

### 1. **GitHub Badges**
Generate Shield.io badges for repositories:

```http
GET /api/github-live/badges/?username=dhyan2309&repo_name=project-name
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "stars": "![Stars](https://img.shields.io/github/stars/dhyan2309/project-name?style=flat)",
    "forks": "![Forks](https://img.shields.io/github/forks/dhyan2309/project-name?style=flat)",
    "issues": "![Issues](https://img.shields.io/github/issues/dhyan2309/project-name?style=flat)",
    "license": "![License](https://img.shields.io/github/license/dhyan2309/project-name?style=flat)",
    "repo_url": "https://github.com/dhyan2309/project-name"
  }
}
```

**Use in README:**
```markdown
# Project Name
![Stars](https://img.shields.io/github/stars/dhyan2309/project-name?style=flat)
![Forks](https://img.shields.io/github/forks/dhyan2309/project-name?style=flat)
```

### 2. **Repository Contributors**
Get top contributors for a repository:

```http
GET /api/github-live/contributors/?username=dhyan2309&repo_name=project-name&limit=10
```

**Response:**
```json
{
  "status": "success",
  "count": 3,
  "data": [
    {
      "name": "contributor-username",
      "contributions": 42,
      "avatar": "https://avatars.githubusercontent.com/u/...",
      "profile": "https://github.com/contributor-username"
    }
  ]
}
```

### 3. **Repository Releases**
Get latest releases and versions:

```http
GET /api/github-live/releases/?username=dhyan2309&repo_name=project-name&limit=5
```

**Response:**
```json
{
  "status": "success",
  "count": 3,
  "data": [
    {
      "tag": "v1.0.0",
      "name": "Release 1.0.0",
      "published": "2026-07-27T10:30:00Z",
      "prerelease": false,
      "draft": false,
      "download_url": "https://github.com/dhyan2309/project-name/releases/tag/v1.0.0"
    }
  ]
}
```

### 4. **README Content**
Fetch README content for a repository:

```http
GET /api/github-live/readme/?username=dhyan2309&repo_name=project-name
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "repo_name": "project-name",
    "readme": "# Project Name\n\nProject description and details...\n\n## Features\n..."
  }
}
```

### 5. **Enhanced Profile Summary**
Get comprehensive portfolio summary with all statistics:

```http
GET /api/github-live/enhanced_profile/?username=dhyan2309
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "profile": {
      "name": "Ghanshyam",
      "login": "dhyan2309",
      "bio": "Developer bio",
      "avatar": "https://avatars.githubusercontent.com/u/...",
      "location": "Ahmedabad",
      "twitter": "twitter_username",
      "blog": "portfolio.com",
      "company": "Company Name",
      "followers": 25,
      "following": 50
    },
    "stats": {
      "total_repos": 15,
      "total_stars": 45,
      "total_forks": 12,
      "languages_used": 8
    },
    "featured": {
      "most_starred": "most-starred-repo",
      "largest": "largest-repo",
      "most_forked": "most-forked-repo"
    },
    "most_used_language": {
      "language": "Python",
      "count": 8,
      "all_languages": {"Python": 8, "JavaScript": 4, "HTML": 3}
    },
    "yearly_activity": [
      {"year": "2024", "repos": 5},
      {"year": "2025", "repos": 7},
      {"year": "2026", "repos": 3}
    ],
    "contribution_data": [
      {"name": "repo-1", "stars": 10, "forks": 2, "watchers": 5},
      {"name": "repo-2", "stars": 8, "forks": 1, "watchers": 3}
    ]
  }
}
```

---

## 💻 Usage Examples

### Python
```python
from portfolio_api.github_enhanced import EnhancedGitHubRepo, get_enhanced_github_profile

github = EnhancedGitHubRepo('dhyan2309')

# Get badges
badges = github.get_repository_badges('project-name')
print(badges)

# Get contributors
contributors = github.get_contributors('project-name', limit=10)
for contrib in contributors:
    print(f"{contrib['name']}: {contrib['contributions']} contributions")

# Get releases
releases = github.get_repo_releases('project-name', limit=5)
for release in releases:
    print(f"{release['tag']} - {release['published']}")

# Get README
readme = github.get_readme_content('project-name')
print(readme[:200])

# Get repository size info
size_info = github.get_repo_size_info('project-name')
print(f"Repository size: {size_info['size_formatted']}")

# Get commits last week
commits = github.get_repo_commits_last_week('project-name')
print(f"Commits last week: {commits['commits_last_week']}")

# Get issues stats
issues = github.get_repo_issues_stats('project-name')
print(f"Open issues: {issues['open_issues']}")

# Get repository topics
topics = github.get_repo_topics('project-name')
print(f"Topics: {topics}")

# Get enhanced profile summary
profile = get_enhanced_github_profile('dhyan2309')
print(f"Total Stars: {profile['stats']['total_stars']}")
```

### JavaScript/React
```javascript
// Get badges
fetch('/api/github-live/badges/?repo_name=project-name')
  .then(r => r.json())
  .then(data => {
    document.getElementById('badges').innerHTML = `
      <p>${data.data.stars}</p>
      <p>${data.data.forks}</p>
    `;
  });

// Get contributors
fetch('/api/github-live/contributors/?repo_name=project-name&limit=10')
  .then(r => r.json())
  .then(data => {
    console.log('Contributors:', data.data);
    data.data.forEach(contrib => {
      console.log(`${contrib.name}: ${contrib.contributions} contributions`);
    });
  });

// Get releases
fetch('/api/github-live/releases/?repo_name=project-name&limit=5')
  .then(r => r.json())
  .then(data => {
    data.data.forEach(release => {
      console.log(`${release.tag} - Released ${release.published}`);
    });
  });

// Get README
fetch('/api/github-live/readme/?repo_name=project-name')
  .then(r => r.json())
  .then(data => {
    document.getElementById('readme').innerHTML = markdownToHtml(data.data.readme);
  });

// Get enhanced profile
fetch('/api/github-live/enhanced_profile/')
  .then(r => r.json())
  .then(data => {
    console.log('Profile:', data.data.profile);
    console.log('Stats:', data.data.stats);
    console.log('Most starred:', data.data.featured.most_starred);
  });
```

### cURL
```bash
# Get badges
curl http://localhost:8000/api/github-live/badges/?repo_name=project-name

# Get contributors
curl http://localhost:8000/api/github-live/contributors/?repo_name=project-name

# Get releases
curl http://localhost:8000/api/github-live/releases/?repo_name=project-name

# Get README
curl http://localhost:8000/api/github-live/readme/?repo_name=project-name

# Get enhanced profile
curl http://localhost:8000/api/github-live/enhanced_profile/
```

---

## 🎯 Display Examples

### 1. Repository Card with Badges
```html
<div class="repo-card">
  <h3>Project Name</h3>
  <div class="badges" id="badges"></div>
  <p class="description">Project description</p>
  <div class="contributors" id="contributors"></div>
</div>

<script>
fetch('/api/github-live/badges/?repo_name=project-name')
  .then(r => r.json())
  .then(data => {
    document.getElementById('badges').innerHTML = `
      <img src="${data.data.stars.split('(')[1].split(')')[0]}" alt="Stars">
      <img src="${data.data.forks.split('(')[1].split(')')[0]}" alt="Forks">
    `;
  });
</script>
```

### 2. Contributors Section
```javascript
fetch('/api/github-live/contributors/?repo_name=project-name&limit=5')
  .then(r => r.json())
  .then(data => {
    const html = data.data.map(c => `
      <div class="contributor">
        <img src="${c.avatar}" alt="${c.name}">
        <a href="${c.profile}">${c.name}</a>
        <span>${c.contributions} commits</span>
      </div>
    `).join('');
    document.getElementById('contributors').innerHTML = html;
  });
```

### 3. Releases Timeline
```javascript
fetch('/api/github-live/releases/?repo_name=project-name&limit=10')
  .then(r => r.json())
  .then(data => {
    const timeline = data.data.map(r => `
      <div class="release">
        <h4>${r.tag}</h4>
        <p>${new Date(r.published).toLocaleDateString()}</p>
        <a href="${r.download_url}">Download</a>
      </div>
    `).join('');
    document.getElementById('releases').innerHTML = timeline;
  });
```

### 4. Profile Summary Card
```javascript
fetch('/api/github-live/enhanced_profile/')
  .then(r => r.json())
  .then(data => {
    const d = data.data;
    document.getElementById('profile').innerHTML = `
      <img src="${d.profile.avatar}" alt="Avatar">
      <h2>${d.profile.name}</h2>
      <p>${d.profile.bio}</p>
      <div class="stats">
        <div>
          <strong>${d.stats.total_repos}</strong>
          <span>Repositories</span>
        </div>
        <div>
          <strong>${d.stats.total_stars}</strong>
          <span>Stars</span>
        </div>
        <div>
          <strong>${d.profile.followers}</strong>
          <span>Followers</span>
        </div>
      </div>
    `;
  });
```

---

## 📊 Advanced Features

### 1. Repository Statistics
- **Commits Last Week** - Track active development
- **Issues Statistics** - Open/closed issues
- **Size Information** - KB/MB size
- **Topics** - Repository tags

### 2. Contribution Data
- **Most Used Language** - Primary language
- **Yearly Activity** - Repos by year
- **Contribution Graph** - Top 10 repos by stats

### 3. Profile Insights
- **Featured Repositories** - Most starred, largest, most forked
- **Language Distribution** - Languages used
- **Social Stats** - Followers, following, blog, Twitter

---

## 🔄 Caching

All enhanced features cached for 1 hour:

```
Cache Keys:
- badges_{username}_{repo}
- contributors_{username}_{repo}
- releases_{username}_{repo}
- readme_{username}_{repo}
- portfolio_summary_{username}
- contrib_graph_{username}
- yearly_activity_{username}
```

---

## ✨ Complete API Endpoints

```
/api/github-live/all/                 - All repositories
/api/github-live/trending/            - Most starred
/api/github-live/recent/              - Recently updated
/api/github-live/detail/              - Full details + README
/api/github-live/languages/           - Language statistics
/api/github-live/contributions/       - Contribution stats

NEW ENHANCED ENDPOINTS:
/api/github-live/badges/              - GitHub badges
/api/github-live/contributors/        - Top contributors
/api/github-live/releases/            - Latest releases
/api/github-live/readme/              - README content
/api/github-live/enhanced_profile/    - Portfolio summary
```

---

## 🎨 Use Cases

1. **Portfolio Homepage** - Show enhanced profile card
2. **Projects Gallery** - Display with badges and stats
3. **Releases Page** - Track versions and updates
4. **Contributors Wall** - Show team behind project
5. **Activity Dashboard** - Yearly and weekly stats
6. **README Display** - Show project documentation

---

## 📞 Support

For questions:
- Email: gp262099@gmail.com
- Documentation: Read LIVE_REPOSITORIES.md
- GitHub: https://github.com/dhyan2309

---

**Last Updated:** July 27, 2026
