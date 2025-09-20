#!/usr/bin/env python
"""
Script to collect static files for CompliEdge
"""

import os
import sys
import django
from django.core.management import execute_from_command_line

def main():
    """Collect static files"""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'compliedge.settings')
    
    try:
        # Check if we're already in Django context
        django.setup()
    except Exception:
        pass
    
    # Add the current directory to Python path
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    
    # Collect static files
    execute_from_command_line(['manage.py', 'collectstatic', '--noinput'])

if __name__ == '__main__':
    main()