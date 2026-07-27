#!/usr/bin/env python
"""Test enhanced GitHub features"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from portfolio_api.github_enhanced import EnhancedGitHubRepo, get_enhanced_github_profile

print('\n' + '='*70)
print('ENHANCED GITHUB FEATURES TEST')
print('='*70 + '\n')

username = 'dhyan2309'
repo_name = 'FITNESSMASTER1'

github = EnhancedGitHubRepo(username)

# Test 1: Badges
print('🔍 TEST 1: Getting GitHub badges...')
try:
    badges = github.get_repository_badges(repo_name)
    print('✅ SUCCESS\n')
    print(f'  Stars badge: {badges["stars"][:50]}...')
    print(f'  Forks badge: {badges["forks"][:50]}...')
    print(f'  Repo URL: {badges["repo_url"]}\n')
except Exception as e:
    print(f'❌ ERROR: {str(e)}\n')

# Test 2: Topics
print('🔍 TEST 2: Getting repository topics...')
try:
    topics = github.get_repo_topics(repo_name)
    print(f'✅ SUCCESS: Found {len(topics)} topics')
    if topics:
        print(f'  Topics: {", ".join(topics)}\n')
    else:
        print('  No topics found\n')
except Exception as e:
    print(f'❌ ERROR: {str(e)}\n')

# Test 3: Repository Size
print('🔍 TEST 3: Getting repository size...')
try:
    size_info = github.get_repo_size_info(repo_name)
    if size_info:
        print('✅ SUCCESS')
        print(f'  Size: {size_info["size_formatted"]}\n')
    else:
        print('❌ Could not fetch size\n')
except Exception as e:
    print(f'❌ ERROR: {str(e)}\n')

# Test 4: Issues Statistics
print('🔍 TEST 4: Getting issues statistics...')
try:
    issues = github.get_repo_issues_stats(repo_name)
    if issues:
        print('✅ SUCCESS')
        print(f'  Open Issues: {issues.get("open_issues", 0)}')
        print(f'  Total Watchers: {issues.get("total_watchers", 0)}\n')
    else:
        print('❌ Could not fetch stats\n')
except Exception as e:
    print(f'❌ ERROR: {str(e)}\n')

# Test 5: Contributors
print('🔍 TEST 5: Getting contributors...')
try:
    contributors = github.get_contributors(repo_name, limit=5)
    print(f'✅ SUCCESS: Found {len(contributors)} contributors\n')
    if contributors:
        for i, contrib in enumerate(contributors[:3], 1):
            print(f'  {i}. {contrib["name"]} - {contrib["contributions"]} contributions')
    print()
except Exception as e:
    print(f'❌ ERROR: {str(e)}\n')

# Test 6: Releases
print('🔍 TEST 6: Getting releases...')
try:
    releases = github.get_repo_releases(repo_name, limit=5)
    print(f'✅ SUCCESS: Found {len(releases)} releases\n')
    if releases:
        for release in releases[:2]:
            print(f'  {release["tag"]} - {release["published"][:10]}')
    else:
        print('  No releases found')
    print()
except Exception as e:
    print(f'❌ ERROR: {str(e)}\n')

# Test 7: README
print('🔍 TEST 7: Getting README content...')
try:
    readme = github.get_readme_content(repo_name)
    if readme:
        print('✅ SUCCESS')
        print(f'  README length: {len(readme)} characters')
        print(f'  Preview: {readme[:100]}...\n')
    else:
        print('⚠️  No README found\n')
except Exception as e:
    print(f'❌ ERROR: {str(e)}\n')

# Test 8: Most Used Language
print('🔍 TEST 8: Getting most used language...')
try:
    lang = github.get_most_used_language()
    if lang:
        print('✅ SUCCESS')
        print(f'  Most used: {lang["language"]}')
        print(f'  Used in {lang["count"]} repositories')
        print(f'  All languages: {dict(list(lang["all_languages"].items())[:5])}\n')
    else:
        print('❌ Could not fetch language data\n')
except Exception as e:
    print(f'❌ ERROR: {str(e)}\n')

# Test 9: Enhanced Profile
print('🔍 TEST 9: Getting enhanced profile summary...')
try:
    profile = get_enhanced_github_profile(username)
    if profile:
        print('✅ SUCCESS')
        print(f'  Name: {profile["profile"]["name"]}')
        print(f'  Bio: {profile["profile"]["bio"]}')
        print(f'  Total Repos: {profile["stats"]["total_repos"]}')
        print(f'  Total Stars: {profile["stats"]["total_stars"]}')
        print(f'  Languages Used: {profile["stats"]["languages_used"]}')
        print(f'  Most Starred: {profile["featured"]["most_starred"]}')
        print(f'  Followers: {profile["profile"]["followers"]}\n')
    else:
        print('❌ Could not fetch profile\n')
except Exception as e:
    print(f'❌ ERROR: {str(e)}\n')

print('='*70)
print('✅ ENHANCED FEATURES TESTING COMPLETED!')
print('='*70 + '\n')
