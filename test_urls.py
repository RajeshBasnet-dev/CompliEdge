#!/usr/bin/env python
"""
Test script to verify URL configurations
"""

import os
import sys
import django
from django.conf import settings
from django.urls import reverse

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'compliedge.settings')

try:
    django.setup()
    print("Django setup successful")
    
    # Test password reset URLs
    try:
        password_reset_url = reverse('users:password_reset')
        print(f"Password reset URL: {password_reset_url}")
    except Exception as e:
        print(f"Error reversing password_reset URL: {e}")
    
    try:
        password_reset_done_url = reverse('users:password_reset_done')
        print(f"Password reset done URL: {password_reset_done_url}")
    except Exception as e:
        print(f"Error reversing password_reset_done URL: {e}")
        
    try:
        password_reset_confirm_url = reverse('users:password_reset_confirm', kwargs={'uidb64': 'test', 'token': 'test'})
        print(f"Password reset confirm URL: {password_reset_confirm_url}")
    except Exception as e:
        print(f"Error reversing password_reset_confirm URL: {e}")
        
    try:
        password_reset_complete_url = reverse('users:password_reset_complete')
        print(f"Password reset complete URL: {password_reset_complete_url}")
    except Exception as e:
        print(f"Error reversing password_reset_complete URL: {e}")
        
    # Test organization onboarding URLs
    try:
        create_company_url = reverse('users:create_company')
        print(f"Create company URL: {create_company_url}")
    except Exception as e:
        print(f"Error reversing create_company URL: {e}")
        
    try:
        accept_invitation_url = reverse('users:accept_invitation', kwargs={'token': 'test'})
        print(f"Accept invitation URL: {accept_invitation_url}")
    except Exception as e:
        print(f"Error reversing accept_invitation URL: {e}")
        
    try:
        company_detail_url = reverse('users:company_detail', kwargs={'pk': 1})
        print(f"Company detail URL: {company_detail_url}")
    except Exception as e:
        print(f"Error reversing company_detail URL: {e}")
        
    try:
        revoke_invitation_url = reverse('users:revoke_invitation', kwargs={'pk': 1})
        print(f"Revoke invitation URL: {revoke_invitation_url}")
    except Exception as e:
        print(f"Error reversing revoke_invitation URL: {e}")
        
except Exception as e:
    print(f"Django setup failed: {e}")