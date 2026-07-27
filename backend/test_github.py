#!/usr/bin/env python
"""Test script for GitHub integration"""

import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from portfolio_api.github_integration import GitHubAPI, get_github_contribution_card

print('\n' + '='*70)
print('GITHUB INTEGRATION TEST')
print('='*70)

username = 'dhyan2309'
github = GitHubAPI(username)

# Test 1: Get Profile
print(f'\n🔍 TEST 1: Fetching GitHub Profile for {username}...')
try:
    profile = github.get_user_profile()
    if profile:
        print('✅ SUCCESS')
        print(f'   Name: {profile.get("name")}')
        print(f'   Bio: {profile.get("bio")}')
        print(f'   Location: {profile.get("location")}')
        print(f'   Repos: {profile.get("public_repos")}')
        print(f'   Followers: {profile.get("followers")}')
    else:
        print('❌ FAILED: No profile data')
except Exception as e:
    print(f'❌ ERROR: {str(e)}')

# Test 2: Get Repositories
print(f'\n🔍 TEST 2: Fetching Repositories...')
try:
    repos = github.get_repositories(per_page=5)
    if repos:
        print(f'✅ SUCCESS: Found {len(repos)} repositories')
        for i, repo in enumerate(repos[:3], 1):
            print(f'   {i}. {repo["name"]} (⭐ {repo["stars"]}, 🍴 {repo["forks"]})')
    else:
        print('❌ FAILED: No repositories found')
except Exception as e:
    print(f'❌ ERROR: {str(e)}')

# Test 3: Get Statistics
print(f'\n🔍 TEST 3: Fetching GitHub Statistics...')
try:
    stats = github.get_github_stats()
    if stats:
        print('✅ SUCCESS')
        print(f'   Total Stars: {stats["total_stars"]}')
        print(f'   Total Forks: {stats["total_forks"]}')
        print(f'   Top Languages: {", ".join([lang[0] for lang in stats["top_languages"]])}')
    else:
        print('❌ FAILED: Could not fetch stats')
except Exception as e:
    print(f'❌ ERROR: {str(e)}')

# Test 4: Get Contribution Card
print(f'\n🔍 TEST 4: Fetching Contribution Card Data...')
try:
    card = get_github_contribution_card(username)
    if card:
        print('✅ SUCCESS')
        print(f'   Username: {card["username"]}')
        print(f'   Name: {card["name"]}')
        print(f'   Repos: {card["stats"]["repos"]}')
        print(f'   Followers: {card["stats"]["followers"]}')
        print(f'   Total Stars: {card["stats"]["stars"]}')
    else:
        print('❌ FAILED: Could not fetch card data')
except Exception as e:
    print(f'❌ ERROR: {str(e)}')

print('\n' + '='*70)
print('TEST COMPLETE')
print('='*70 + '\n')
