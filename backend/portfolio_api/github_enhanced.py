"""
Enhanced GitHub Integration
Advanced features for portfolio showcase
"""

import requests
import os
from datetime import datetime, timedelta
from django.core.cache import cache


class EnhancedGitHubRepo:
    """Advanced GitHub repository features"""
    
    def __init__(self, username='dhyan2309', token=None):
        self.username = username
        self.token = token or os.environ.get('GITHUB_API_TOKEN', '')
        self.base_url = 'https://api.github.com'
        self.headers = self._get_headers()
        self.cache_timeout = 3600
    
    def _get_headers(self):
        """Prepare request headers"""
        headers = {
            'Accept': 'application/vnd.github.v3+json',
            'User-Agent': 'Portfolio-Enhanced'
        }
        if self.token:
            headers['Authorization'] = f'token {self.token}'
        return headers
    
    def _make_request(self, url, params=None, timeout=10):
        """Make API request"""
        try:
            response = requests.get(url, headers=self.headers, params=params, timeout=timeout)
            response.raise_for_status()
            return response.json()
        except:
            return None
    
    def get_repository_badges(self, repo_name):
        """Generate GitHub badges for repository"""
        badges = {
            'stars': f'![Stars](https://img.shields.io/github/stars/{self.username}/{repo_name}?style=flat)',
            'forks': f'![Forks](https://img.shields.io/github/forks/{self.username}/{repo_name}?style=flat)',
            'issues': f'![Issues](https://img.shields.io/github/issues/{self.username}/{repo_name}?style=flat)',
            'license': f'![License](https://img.shields.io/github/license/{self.username}/{repo_name}?style=flat)',
            'repo_url': f'https://github.com/{self.username}/{repo_name}',
        }
        return badges
    
    def get_repo_commits_last_week(self, repo_name):
        """Get commit count for last 7 days"""
        cache_key = f'commits_week_{self.username}_{repo_name}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        try:
            # Get commits from last week
            week_ago = (datetime.now() - timedelta(days=7)).isoformat() + 'Z'
            url = f'{self.base_url}/repos/{self.username}/{repo_name}/commits'
            params = {
                'since': week_ago,
                'per_page': 100
            }
            
            data = self._make_request(url, params)
            if data and isinstance(data, list):
                commit_count = len(data)
                result = {
                    'commits_last_week': commit_count,
                    'is_active': commit_count > 0,
                    'last_commit_date': data[0].get('commit', {}).get('author', {}).get('date') if data else None
                }
                cache.set(cache_key, result, self.cache_timeout)
                return result
        except:
            pass
        
        return {'commits_last_week': 0, 'is_active': False}
    
    def get_repo_issues_stats(self, repo_name):
        """Get repository issues statistics"""
        cache_key = f'issues_stats_{self.username}_{repo_name}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        try:
            url = f'{self.base_url}/repos/{self.username}/{repo_name}'
            data = self._make_request(url)
            
            if data:
                stats = {
                    'open_issues': data.get('open_issues_count', 0),
                    'total_watchers': data.get('watchers_count', 0),
                    'network_count': data.get('network_count', 0),
                }
                cache.set(cache_key, stats, self.cache_timeout)
                return stats
        except:
            pass
        
        return {'open_issues': 0, 'total_watchers': 0}
    
    def get_repo_topics(self, repo_name):
        """Get repository topics/tags"""
        cache_key = f'topics_{self.username}_{repo_name}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        try:
            url = f'{self.base_url}/repos/{self.username}/{repo_name}'
            data = self._make_request(url)
            
            if data:
                topics = data.get('topics', [])
                cache.set(cache_key, topics, self.cache_timeout)
                return topics
        except:
            pass
        
        return []
    
    def get_most_used_language(self):
        """Get most used programming language"""
        cache_key = f'most_used_lang_{self.username}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        try:
            url = f'{self.base_url}/users/{self.username}/repos'
            params = {'per_page': 100, 'type': 'owner'}
            data = self._make_request(url, params)
            
            if data:
                languages = {}
                for repo in data:
                    lang = repo.get('language')
                    if lang:
                        languages[lang] = languages.get(lang, 0) + 1
                
                if languages:
                    most_used = max(languages.items(), key=lambda x: x[1])
                    result = {
                        'language': most_used[0],
                        'count': most_used[1],
                        'all_languages': languages
                    }
                    cache.set(cache_key, result, self.cache_timeout)
                    return result
        except:
            pass
        
        return None
    
    def get_readme_content(self, repo_name):
        """Get README content for repository"""
        cache_key = f'readme_{self.username}_{repo_name}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        try:
            url = f'{self.base_url}/repos/{self.username}/{repo_name}/readme'
            response = requests.get(
                url,
                headers={**self.headers, 'Accept': 'application/vnd.github.v3.raw'},
                timeout=5
            )
            
            if response.status_code == 200:
                content = response.text
                # Cache it
                cache.set(cache_key, content, self.cache_timeout)
                return content
        except:
            pass
        
        return None
    
    def get_contributors(self, repo_name, limit=10):
        """Get top contributors for a repository"""
        cache_key = f'contributors_{self.username}_{repo_name}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        try:
            url = f'{self.base_url}/repos/{self.username}/{repo_name}/contributors'
            params = {'per_page': limit}
            data = self._make_request(url, params)
            
            if data:
                contributors = []
                for contrib in data:
                    contributors.append({
                        'name': contrib.get('login'),
                        'contributions': contrib.get('contributions'),
                        'avatar': contrib.get('avatar_url'),
                        'profile': contrib.get('html_url'),
                    })
                
                cache.set(cache_key, contributors, self.cache_timeout)
                return contributors
        except:
            pass
        
        return []
    
    def get_repo_releases(self, repo_name, limit=5):
        """Get latest releases for a repository"""
        cache_key = f'releases_{self.username}_{repo_name}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        try:
            url = f'{self.base_url}/repos/{self.username}/{repo_name}/releases'
            params = {'per_page': limit}
            data = self._make_request(url, params)
            
            if data:
                releases = []
                for release in data:
                    releases.append({
                        'tag': release.get('tag_name'),
                        'name': release.get('name'),
                        'published': release.get('published_at'),
                        'prerelease': release.get('prerelease'),
                        'draft': release.get('draft'),
                        'download_url': release.get('html_url'),
                    })
                
                cache.set(cache_key, releases, self.cache_timeout)
                return releases
        except:
            pass
        
        return []
    
    def get_dependents(self, repo_name):
        """Get dependent repositories (packages using this library)"""
        # Note: This requires web scraping or GraphQL, limited via REST API
        cache_key = f'dependents_{self.username}_{repo_name}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        try:
            # Try to get from GitHub API (limited availability)
            url = f'{self.base_url}/repos/{self.username}/{repo_name}/dependents'
            data = self._make_request(url)
            
            if data:
                cache.set(cache_key, data, self.cache_timeout)
                return data
        except:
            pass
        
        return None
    
    def get_repo_size_info(self, repo_name):
        """Get repository size information"""
        cache_key = f'size_{self.username}_{repo_name}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        try:
            url = f'{self.base_url}/repos/{self.username}/{repo_name}'
            data = self._make_request(url)
            
            if data:
                size_kb = data.get('size', 0)
                size_mb = round(size_kb / 1024, 2)
                
                size_info = {
                    'size_kb': size_kb,
                    'size_mb': size_mb,
                    'size_formatted': f'{size_mb} MB' if size_mb > 0 else f'{size_kb} KB',
                }
                cache.set(cache_key, size_info, self.cache_timeout)
                return size_info
        except:
            pass
        
        return None
    
    def get_portfolio_summary(self):
        """Get comprehensive portfolio summary"""
        cache_key = f'portfolio_summary_{self.username}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        try:
            url = f'{self.base_url}/users/{self.username}'
            profile = self._make_request(url)
            
            if profile:
                repos_url = f'{self.base_url}/users/{self.username}/repos'
                repos = self._make_request(repos_url, {'per_page': 100})
                
                if repos:
                    summary = {
                        'profile': {
                            'name': profile.get('name'),
                            'login': profile.get('login'),
                            'bio': profile.get('bio'),
                            'avatar': profile.get('avatar_url'),
                            'location': profile.get('location'),
                            'twitter': profile.get('twitter_username'),
                            'blog': profile.get('blog'),
                            'company': profile.get('company'),
                            'followers': profile.get('followers'),
                            'following': profile.get('following'),
                        },
                        'stats': {
                            'total_repos': len([r for r in repos if not r.get('fork')]),
                            'total_stars': sum(r.get('stargazers_count', 0) for r in repos),
                            'total_forks': sum(r.get('forks_count', 0) for r in repos),
                            'languages_used': len(set(r.get('language') for r in repos if r.get('language'))),
                        },
                        'featured': {
                            'most_starred': max(repos, key=lambda x: x.get('stargazers_count', 0))['name'] if repos else None,
                            'largest': max(repos, key=lambda x: x.get('size', 0))['name'] if repos else None,
                            'most_forked': max(repos, key=lambda x: x.get('forks_count', 0))['name'] if repos else None,
                        }
                    }
                    cache.set(cache_key, summary, self.cache_timeout)
                    return summary
        except:
            pass
        
        return None
    
    def get_contribution_graph_data(self):
        """Get contribution data for visualization"""
        cache_key = f'contrib_graph_{self.username}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        try:
            url = f'{self.base_url}/users/{self.username}/repos'
            repos = self._make_request(url, {'per_page': 100})
            
            if repos:
                # Calculate contributions by repository
                data = []
                for repo in repos[:10]:  # Top 10
                    data.append({
                        'name': repo.get('name'),
                        'stars': repo.get('stargazers_count', 0),
                        'forks': repo.get('forks_count', 0),
                        'watchers': repo.get('watchers_count', 0),
                    })
                
                cache.set(cache_key, data, self.cache_timeout)
                return data
        except:
            pass
        
        return []
    
    def get_yearly_activity(self):
        """Get yearly activity statistics"""
        cache_key = f'yearly_activity_{self.username}'
        cached = cache.get(cache_key)
        if cached:
            return cached
        
        try:
            url = f'{self.base_url}/users/{self.username}/repos'
            repos = self._make_request(url, {'per_page': 100})
            
            if repos:
                # Group by year created
                yearly = {}
                for repo in repos:
                    created = repo.get('created_at', '')
                    if created:
                        year = created[:4]
                        yearly[year] = yearly.get(year, 0) + 1
                
                # Sort by year
                sorted_yearly = sorted(yearly.items())
                
                result = [
                    {'year': year, 'repos': count}
                    for year, count in sorted_yearly
                ]
                
                cache.set(cache_key, result, self.cache_timeout)
                return result
        except:
            pass
        
        return []


def get_enhanced_github_profile(username='dhyan2309'):
    """Get enhanced GitHub profile with all details"""
    github = EnhancedGitHubRepo(username)
    
    summary = github.get_portfolio_summary()
    if summary:
        summary['most_used_language'] = github.get_most_used_language()
        summary['yearly_activity'] = github.get_yearly_activity()
        summary['contribution_data'] = github.get_contribution_graph_data()
    
    return summary
