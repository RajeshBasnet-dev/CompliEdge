#!/usr/bin/env python
"""
Script to create a superuser for CompliEdge
"""

import os
import sys
import django
from django.core.management import execute_from_command_line

def main():
    """Create a superuser"""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'compliedge.settings')
    
    try:
        # Check if we're already in Django context
        django.setup()
    except Exception:
        pass
    
    # Add the current directory to Python path
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    
    # Create superuser
    execute_from_command_line(['manage.py', 'createsuperuser'])

if __name__ == '__main__':
    main()