"""
GitHub Integration Module
Fetches real GitHub data including repositories, contributions, and statistics
"""

import requests
import os
from datetime import datetime, timedelta
from django.core.cache import cache


class GitHubAPI:
    """Handle GitHub API interactions"""
    
    def __init__(self, username='dhyan2309', token=None):
        self.username = username
        self.token = token or os.environ.get('GITHUB_API_TOKEN', '')
        self.base_url = 'https://api.github.com'
        self.headers = self._get_headers()
    
    def _get_headers(self):
        """Get headers for API requests"""
        headers = {
            'Accept': 'application/vnd.github.v3+json',
            'User-Agent': 'Portfolio-App'
        }
        if self.token:
            headers['Authorization'] = f'token {self.token}'
        return headers
    
    def get_user_profile(self):
        """Fetch user profile information"""
        cache_key = f'github_user_{self.username}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        try:
            url = f'{self.base_url}/users/{self.username}'
            response = requests.get(url, headers=self.headers, timeout=5)
            response.raise_for_status()
            data = response.json()
            
            profile = {
                'login': data.get('login'),
                'name': data.get('name'),
                'bio': data.get('bio'),
                'avatar_url': data.get('avatar_url'),
                'profile_url': data.get('html_url'),
                'public_repos': data.get('public_repos'),
                'followers': data.get('followers'),
                'following': data.get('following'),
                'location': data.get('location'),
                'blog': data.get('blog'),
                'twitter': data.get('twitter_username'),
            }
            
            cache.set(cache_key, profile, 3600)  # Cache for 1 hour
            return profile
        except Exception as e:
            print(f"Error fetching GitHub profile: {str(e)}")
            return None
    
    def get_repositories(self, sort='updated', per_page=10):
        """Fetch user repositories"""
        cache_key = f'github_repos_{self.username}_{sort}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        try:
            url = f'{self.base_url}/users/{self.username}/repos'
            params = {
                'sort': sort,
                'per_page': per_page,
                'type': 'owner'
            }
            response = requests.get(url, headers=self.headers, params=params, timeout=5)
            response.raise_for_status()
            repos_data = response.json()
            
            repos = []
            for repo in repos_data:
                repo_info = {
                    'id': repo.get('id'),
                    'name': repo.get('name'),
                    'description': repo.get('description') or 'No description',
                    'url': repo.get('html_url'),
                    'stars': repo.get('stargazers_count', 0),
                    'forks': repo.get('forks_count', 0),
                    'language': repo.get('language'),
                    'topics': repo.get('topics', []),
                    'updated_at': repo.get('updated_at'),
                    'is_fork': repo.get('fork'),
                }
                repos.append(repo_info)
            
            cache.set(cache_key, repos, 3600)
            return repos
        except Exception as e:
            print(f"Error fetching GitHub repos: {str(e)}")
            return []
    
    def get_repository_languages(self, repo_name):
        """Get programming languages used in a repository"""
        cache_key = f'github_langs_{self.username}_{repo_name}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        try:
            url = f'{self.base_url}/repos/{self.username}/{repo_name}/languages'
            response = requests.get(url, headers=self.headers, timeout=5)
            response.raise_for_status()
            
            languages = response.json()
            # Calculate percentages
            total_bytes = sum(languages.values())
            if total_bytes == 0:
                return {}
            
            language_stats = {
                lang: {
                    'bytes': bytes_count,
                    'percentage': round((bytes_count / total_bytes) * 100, 2)
                }
                for lang, bytes_count in languages.items()
            }
            
            cache.set(cache_key, language_stats, 3600)
            return language_stats
        except Exception as e:
            print(f"Error fetching repo languages: {str(e)}")
            return {}
    
    def get_github_stats(self):
        """Fetch comprehensive GitHub statistics"""
        cache_key = f'github_stats_{self.username}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        try:
            profile = self.get_user_profile()
            if not profile:
                return None
            
            repos = self.get_repositories(per_page=100)
            
            # Calculate stats
            total_stars = sum(repo['stars'] for repo in repos)
            total_forks = sum(repo['forks'] for repo in repos)
            languages = {}
            
            for repo in repos:
                if repo['language']:
                    languages[repo['language']] = languages.get(repo['language'], 0) + 1
            
            stats = {
                'profile': profile,
                'total_repositories': len(repos),
                'total_stars': total_stars,
                'total_forks': total_forks,
                'top_languages': sorted(
                    languages.items(),
                    key=lambda x: x[1],
                    reverse=True
                )[:5],
                'repositories': repos[:10],  # Top 10 repos
            }
            
            cache.set(cache_key, stats, 3600)
            return stats
        except Exception as e:
            print(f"Error fetching GitHub stats: {str(e)}")
            return None
    
    def get_contribution_streak(self):
        """
        Get contribution information
        Note: GitHub GraphQL would be better for contributions,
        but this provides REST alternative
        """
        try:
            repos = self.get_repositories(sort='pushed', per_page=50)
            
            # Find most recent commit date
            if repos:
                most_recent = repos[0].get('updated_at')
                if most_recent:
                    last_update = datetime.fromisoformat(most_recent.replace('Z', '+00:00'))
                    days_since = (datetime.now(last_update.tzinfo) - last_update).days
                    
                    return {
                        'last_activity': most_recent,
                        'days_since_activity': days_since,
                        'is_active': days_since <= 7,
                    }
            
            return {'is_active': False, 'days_since_activity': None}
        except Exception as e:
            print(f"Error fetching contribution streak: {str(e)}")
            return {'is_active': False}


def get_github_contribution_card(username='dhyan2309'):
    """
    Generate GitHub contribution card data
    Returns HTML-ready data for displaying GitHub stats
    """
    github = GitHubAPI(username)
    stats = github.get_github_stats()
    
    if not stats:
        return None
    
    profile = stats['profile']
    
    card_data = {
        'username': profile['login'],
        'name': profile['name'],
        'avatar': profile['avatar_url'],
        'bio': profile['bio'],
        'profile_url': profile['profile_url'],
        'location': profile['location'],
        'twitter': profile['twitter'],
        'blog': profile['blog'],
        'stats': {
            'repos': profile['public_repos'],
            'followers': profile['followers'],
            'following': profile['following'],
            'stars': stats['total_stars'],
            'forks': stats['total_forks'],
        },
        'top_languages': [
            {'name': lang, 'count': count}
            for lang, count in stats['top_languages']
        ],
        'recent_repos': [
            {
                'name': repo['name'],
                'url': repo['url'],
                'description': repo['description'],
                'stars': repo['stars'],
                'language': repo['language'],
                'topics': repo['topics'],
            }
            for repo in stats['repositories']
        ]
    }
    
    return card_data
