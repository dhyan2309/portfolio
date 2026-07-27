#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from portfolio_api.github_live import LiveGitHubRepo

print('\n' + '='*70)
print('LIVE GITHUB REPOSITORIES TEST')
print('='*70 + '\n')

github = LiveGitHubRepo('dhyan2309')

# Test 1: Get all repositories
print('🔍 TEST 1: Fetching live repositories...')
try:
    repos = github.get_live_repositories(limit=5)
    print(f'✅ SUCCESS: Found {len(repos)} repositories\n')
    
    for i, repo in enumerate(repos[:3], 1):
        print(f'{i}. {repo["name"]}')
        print(f'   Stars: {repo["stars"]}, Forks: {repo["forks"]}')
        print(f'   Language: {repo["language"]}')
        print(f'   Updated: {repo["updated_at"][:10]}\n')
except Exception as e:
    print(f'❌ ERROR: {str(e)}\n')

# Test 2: Get trending
print('🔍 TEST 2: Fetching trending repositories...')
try:
    trending = github.get_trending_repos(limit=3)
    print(f'✅ SUCCESS: Found {len(trending)} trending repos\n')
    for repo in trending:
        print(f'   {repo["name"]} - Stars: {repo["stars"]}')
    print()
except Exception as e:
    print(f'❌ ERROR: {str(e)}\n')

# Test 3: Get recent activity
print('🔍 TEST 3: Fetching recent activity...')
try:
    recent = github.get_recent_activity(limit=5)
    print(f'✅ SUCCESS: Found {len(recent)} recent updates\n')
    for repo in recent[:3]:
        days = repo.get('days_since_update', 'N/A')
        print(f'   {repo["name"]} - Updated {days} days ago')
    print()
except Exception as e:
    print(f'❌ ERROR: {str(e)}\n')

# Test 4: Get language stats
print('🔍 TEST 4: Fetching language statistics...')
try:
    langs = github.get_language_stats()
    print(f'✅ SUCCESS: Found {len(langs)} languages\n')
    for lang in langs[:5]:
        print(f'   {lang["name"]}: {lang["percentage"]}%')
    print()
except Exception as e:
    print(f'❌ ERROR: {str(e)}\n')

# Test 5: Get contributions
print('🔍 TEST 5: Fetching contribution statistics...')
try:
    contribs = github.get_user_contributions()
    print(f'✅ SUCCESS\n')
    print(f'   Total Repositories: {contribs["total_repos"]}')
    print(f'   Total Stars: {contribs["total_stars"]}')
    print(f'   Total Forks: {contribs["total_forks"]}')
    print(f'   Followers: {contribs["profile"]["followers"]}')
    print(f'   Following: {contribs["profile"]["following"]}\n')
except Exception as e:
    print(f'❌ ERROR: {str(e)}\n')

print('='*70)
print('✅ ALL TESTS COMPLETED!')
print('='*70 + '\n')
