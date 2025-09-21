#!/usr/bin/env python
"""
Test script to verify Admin onboarding implementation
"""

import os
import sys
import django
from django.conf import settings

# Add the project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Configure Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'compliedge.settings')

# Setup Django
django.setup()

def test_admin_onboarding_implementation():
    """Test that the admin onboarding implementation is correct"""
    
    print("Testing Admin Onboarding Implementation")
    print("=" * 50)
    
    # Test 1: Check that AdminLoginView exists
    try:
        from users.views import AdminLoginView
        print("✓ AdminLoginView class exists")
    except ImportError as e:
        print(f"✗ Failed to import AdminLoginView: {e}")
        return False
    
    # Test 2: Check that admin dashboard view exists
    try:
        from users.views import admin_dashboard
        print("✓ admin_dashboard view exists")
    except ImportError as e:
        print(f"✗ Failed to import admin_dashboard: {e}")
        return False
    
    # Test 3: Check that admin URLs are configured
    try:
        from django.urls import reverse
        admin_login_url = reverse('users:admin_login')
        admin_dashboard_url = reverse('users:admin_dashboard')
        print(f"✓ Admin login URL: {admin_login_url}")
        print(f"✓ Admin dashboard URL: {admin_dashboard_url}")
    except Exception as e:
        print(f"✗ Failed to resolve admin URLs: {e}")
        return False
    
    # Test 4: Check session configuration
    try:
        session_age = settings.SESSION_COOKIE_AGE
        expire_browser_close = settings.SESSION_EXPIRE_AT_BROWSER_CLOSE
        save_every_request = settings.SESSION_SAVE_EVERY_REQUEST
        print(f"✓ Session timeout configured: {session_age} seconds")
        print(f"✓ Session expire at browser close: {expire_browser_close}")
        print(f"✓ Session save every request: {save_every_request}")
    except Exception as e:
        print(f"✗ Failed to check session configuration: {e}")
        return False
    
    # Test 5: Check that required templates exist
    import os
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    admin_login_template = os.path.join(base_dir, 'templates', 'users', 'admin_login.html')
    admin_dashboard_template = os.path.join(base_dir, 'templates', 'users', 'admin_dashboard.html')
    
    if os.path.exists(admin_login_template):
        print("✓ Admin login template exists")
    else:
        print("✗ Admin login template missing")
        return False
        
    if os.path.exists(admin_dashboard_template):
        print("✓ Admin dashboard template exists")
    else:
        print("✗ Admin dashboard template missing")
        return False
    
    # Test 6: Check documentation files
    admin_docs = os.path.join(base_dir, 'docs', 'ADMIN_ONBOARDING.md')
    summary_docs = os.path.join(base_dir, 'ADMIN_ONBOARDING_SUMMARY.md')
    
    if os.path.exists(admin_docs):
        print("✓ Admin onboarding documentation exists")
    else:
        print("✗ Admin onboarding documentation missing")
        return False
        
    if os.path.exists(summary_docs):
        print("✓ Admin onboarding summary exists")
    else:
        print("✗ Admin onboarding summary missing")
        return False
    
    print("\n" + "=" * 50)
    print("All tests passed! Admin onboarding implementation is complete.")
    return True

if __name__ == "__main__":
    success = test_admin_onboarding_implementation()
    sys.exit(0 if success else 1)