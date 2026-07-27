"""
Live GitHub Repositories Integration
Provides real-time GitHub data with caching and fallback mechanisms
"""

import requests
import os
from datetime import datetime, timedelta
from django.core.cache import cache
from django.db.models import Q


class LiveGitHubRepo:
    """Real-time GitHub repository data fetcher"""
    
    def __init__(self, username='dhyan2309', token=None):
        self.username = username
        self.token = token or os.environ.get('GITHUB_API_TOKEN', '')
        self.base_url = 'https://api.github.com'
        self.headers = self._get_headers()
        self.cache_timeout = 3600  # 1 hour
    
    def _get_headers(self):
        """Prepare request headers"""
        headers = {
            'Accept': 'application/vnd.github.v3+json',
            'User-Agent': 'Portfolio-Live-Repos'
        }
        if self.token:
            headers['Authorization'] = f'token {self.token}'
        return headers
    
    def _make_request(self, url, params=None, timeout=10):
        """Make API request with error handling"""
        try:
            response = requests.get(url, headers=self.headers, params=params, timeout=timeout)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"GitHub API error: {str(e)}")
            return None
    
    def get_live_repositories(self, sort_by='updated', limit=20):
        """
        Fetch live repositories with real-time data
        
        Args:
            sort_by: 'updated', 'stars', 'pushed'
            limit: Number of repos to fetch
        
        Returns:
            List of repository objects with live data
        """
        cache_key = f'live_repos_{self.username}_{sort_by}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        url = f'{self.base_url}/users/{self.username}/repos'
        params = {
            'sort': sort_by if sort_by in ['updated', 'stars', 'pushed'] else 'updated',
            'per_page': min(limit, 100),
            'type': 'owner'
        }
        
        data = self._make_request(url, params)
        if not data:
            return []
        
        repos = []
        for repo in data:
            repo_info = self._parse_repo_data(repo)
            repos.append(repo_info)
        
        cache.set(cache_key, repos, self.cache_timeout)
        return repos
    
    def _parse_repo_data(self, repo):
        """Parse and structure repository data"""
        return {
            'id': repo.get('id'),
            'name': repo.get('name'),
            'full_name': repo.get('full_name'),
            'description': repo.get('description') or 'No description',
            'url': repo.get('html_url'),
            'homepage': repo.get('homepage'),
            'stars': repo.get('stargazers_count', 0),
            'watchers': repo.get('watchers_count', 0),
            'forks': repo.get('forks_count', 0),
            'open_issues': repo.get('open_issues_count', 0),
            'language': repo.get('language') or 'Unknown',
            'topics': repo.get('topics', []),
            'size': repo.get('size', 0),  # KB
            'updated_at': repo.get('updated_at'),
            'pushed_at': repo.get('pushed_at'),
            'created_at': repo.get('created_at'),
            'is_fork': repo.get('fork', False),
            'is_private': repo.get('private', False),
            'visibility': repo.get('visibility', 'public'),
            'default_branch': repo.get('default_branch', 'main'),
            'archived': repo.get('archived', False),
            'ssh_url': repo.get('ssh_url'),
            'clone_url': repo.get('clone_url'),
            'license': repo.get('license', {}).get('name') if repo.get('license') else None,
            'contributors_url': repo.get('contributors_url'),
            'languages_url': repo.get('languages_url'),
        }
    
    def get_repo_details(self, repo_name):
        """Get detailed information for a specific repository"""
        cache_key = f'repo_details_{self.username}_{repo_name}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        url = f'{self.base_url}/repos/{self.username}/{repo_name}'
        data = self._make_request(url)
        
        if not data:
            return None
        
        repo_detail = self._parse_repo_data(data)
        
        # Get README
        readme = self._get_readme(repo_name)
        repo_detail['readme'] = readme
        
        # Get languages breakdown
        languages = self._get_languages(repo_name)
        repo_detail['languages_breakdown'] = languages
        
        cache.set(cache_key, repo_detail, self.cache_timeout)
        return repo_detail
    
    def _get_readme(self, repo_name):
        """Fetch README content"""
        url = f'{self.base_url}/repos/{self.username}/{repo_name}/readme'
        
        try:
            response = requests.get(
                url,
                headers={**self.headers, 'Accept': 'application/vnd.github.v3.raw'},
                timeout=5
            )
            if response.status_code == 200:
                return response.text[:500]  # First 500 chars
        except:
            pass
        
        return None
    
    def _get_languages(self, repo_name):
        """Get programming languages breakdown"""
        url = f'{self.base_url}/repos/{self.username}/{repo_name}/languages'
        data = self._make_request(url)
        
        if not data:
            return {}
        
        total = sum(data.values())
        if total == 0:
            return {}
        
        return {
            lang: {
                'bytes': bytes_count,
                'percentage': round((bytes_count / total) * 100, 2)
            }
            for lang, bytes_count in data.items()
        }
    
    def get_trending_repos(self, limit=5):
        """Get trending repositories (most starred recently updated)"""
        cache_key = f'trending_repos_{self.username}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        repos = self.get_live_repositories(sort_by='updated', limit=100)
        
        # Filter and sort by stars
        trending = sorted(
            [r for r in repos if not r['is_fork']],
            key=lambda x: x['stars'],
            reverse=True
        )[:limit]
        
        cache.set(cache_key, trending, self.cache_timeout)
        return trending
    
    def get_recent_activity(self, limit=10):
        """Get recently updated repositories"""
        cache_key = f'recent_activity_{self.username}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        repos = self.get_live_repositories(sort_by='updated', limit=limit)
        
        # Calculate days since update
        for repo in repos:
            if repo['pushed_at']:
                pushed = datetime.fromisoformat(repo['pushed_at'].replace('Z', '+00:00'))
                days_ago = (datetime.now(pushed.tzinfo) - pushed).days
                repo['days_since_update'] = days_ago
        
        cache.set(cache_key, repos, self.cache_timeout)
        return repos
    
    def get_language_stats(self):
        """Get overall language statistics"""
        cache_key = f'lang_stats_{self.username}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        repos = self.get_live_repositories(limit=100)
        
        languages = {}
        for repo in repos:
            lang = repo['language']
            if lang and lang != 'Unknown':
                languages[lang] = languages.get(lang, 0) + 1
        
        # Sort by count
        sorted_langs = sorted(
            languages.items(),
            key=lambda x: x[1],
            reverse=True
        )
        
        stats = [
            {'name': lang, 'count': count, 'percentage': 0}
            for lang, count in sorted_langs
        ]
        
        # Calculate percentages
        total = sum(s['count'] for s in stats)
        if total > 0:
            for stat in stats:
                stat['percentage'] = round((stat['count'] / total) * 100, 2)
        
        cache.set(cache_key, stats, self.cache_timeout)
        return stats
    
    def get_user_contributions(self):
        """Get contribution statistics"""
        cache_key = f'contributions_{self.username}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        try:
            # Get user profile for public contributions
            url = f'{self.base_url}/users/{self.username}'
            data = self._make_request(url)
            
            if not data:
                return None
            
            # Get all repos
            repos = self.get_live_repositories(limit=100)
            
            contributions = {
                'total_repos': len([r for r in repos if not r['is_fork']]),
                'total_stars': sum(r['stars'] for r in repos),
                'total_forks': sum(r['forks'] for r in repos),
                'total_watchers': sum(r['watchers'] for r in repos),
                'most_starred': max(repos, key=lambda x: x['stars'])['name'] if repos else None,
                'profile': {
                    'followers': data.get('followers', 0),
                    'following': data.get('following', 0),
                    'public_repos': data.get('public_repos', 0),
                    'public_gists': data.get('public_gists', 0),
                }
            }
            
            cache.set(cache_key, contributions, self.cache_timeout)
            return contributions
        except Exception as e:
            print(f"Error fetching contributions: {str(e)}")
            return None


def get_live_repos_formatted(username='dhyan2309', limit=20):
    """
    Get formatted live repositories for frontend display
    
    Returns structure ready for JSON API response
    """
    github = LiveGitHubRepo(username)
    repos = github.get_live_repositories(limit=limit)
    
    formatted = []
    for repo in repos:
        formatted.append({
            'id': repo['id'],
            'name': repo['name'],
            'description': repo['description'],
            'url': repo['url'],
            'language': repo['language'],
            'topics': repo['topics'],
            'stars': repo['stars'],
            'forks': repo['forks'],
            'watchers': repo['watchers'],
            'open_issues': repo['open_issues'],
            'updated': repo['updated_at'],
            'pushed': repo['pushed_at'],
            'created': repo['created_at'],
            'size_kb': repo['size'],
            'is_fork': repo['is_fork'],
            'archived': repo['archived'],
            'default_branch': repo['default_branch'],
        })
    
    return formatted
