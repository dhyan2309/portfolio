"""
Django management command to seed portfolio with real GitHub project data
Usage: python manage.py seed_github_projects --username dhyan2309
"""

from django.core.management.base import BaseCommand
from portfolio_api.models import ProjectDetail
from portfolio_api.github_integration import GitHubAPI


class Command(BaseCommand):
    help = 'Populate database with real GitHub project data'

    def add_arguments(self, parser):
        parser.add_argument(
            '--username',
            type=str,
            default='dhyan2309',
            help='GitHub username to fetch projects from'
        )

    def handle(self, *args, **options):
        username = options['username']
        self.stdout.write(self.style.SUCCESS(f'🚀 Fetching GitHub projects for {username}...'))
        
        try:
            github = GitHubAPI(username)
            repos = github.get_repositories(sort='updated', per_page=20)
            
            if not repos:
                self.stdout.write(self.style.WARNING('⚠️  No repositories found'))
                return
            
            created_count = 0
            updated_count = 0
            skipped_count = 0
            
            for repo in repos:
                # Skip forks
                if repo.get('is_fork'):
                    skipped_count += 1
                    continue
                
                # Create slug from repo name
                slug_name = repo['name'].lower().replace('_', '-').replace(' ', '-')[:100]
                
                # Get technologies from language (with fallback)
                technologies = repo.get('language') or 'Python'
                if repo.get('topics'):
                    technologies += ', ' + ', '.join(repo['topics'][:3])
                
                project_data = {
                    'title': repo['name'],
                    'description': repo['description'] or f'GitHub Project: {repo["name"]}',
                    'thumbnail': 'https://images.unsplash.com/photo-1517694712202-14dd9538aa97?q=80&w=800',
                    'github_link': repo['url'],
                    'demo_link': repo['url'],
                    'technologies': technologies,  # Guaranteed non-empty now
                    'features': f"Repository: {repo['name']}\nStars: {repo['stars']}\nLanguage: {repo.get('language', 'Not specified')}",
                    'challenges': 'Real project from GitHub',
                    'solutions': f"Visit the repository at {repo['url']} for implementation details",
                }
                
                obj, created = ProjectDetail.objects.update_or_create(
                    slug_name=slug_name,
                    defaults=project_data
                )
                
                if created:
                    created_count += 1
                    status_msg = '✨ Created'
                else:
                    updated_count += 1
                    status_msg = '✅ Updated'
                
                self.stdout.write(f"  {status_msg}: {repo['name']}")
            
            self.stdout.write(self.style.SUCCESS(
                f'\n✅ Seeding complete!'
            ))
            self.stdout.write(f'   Created: {created_count}')
            self.stdout.write(f'   Updated: {updated_count}')
            if skipped_count > 0:
                self.stdout.write(f'   Skipped (forks): {skipped_count}')
        
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'❌ Error: {str(e)}'))

