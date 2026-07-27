"""
WSGI config for Vercel deployment
"""

import os
import sys
from pathlib import Path

# Add backend to path
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR / 'backend'))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

from django.core.wsgi import get_wsgi_application

# Mark as Vercel deployment
os.environ['VERCEL'] = '1'

application = get_wsgi_application()
app = application

