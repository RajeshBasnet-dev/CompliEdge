"""
Test script to verify login URLs are properly configured
"""
import os
import sys
import django
from django.conf import settings
from django.urls import reverse

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Configure Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'compliedge.settings')
django.setup()

def test_login_urls():
    try:
        # Test that the login URL can be reversed
        login_url = reverse('users:login')
        print(f"✓ Login URL: {login_url}")
        
        # Test that the register URL can be reversed
        register_url = reverse('users:register')
        print(f"✓ Register URL: {register_url}")
        
        # Test that the password reset URL can be reversed
        password_reset_url = reverse('users:password_reset')
        print(f"✓ Password Reset URL: {password_reset_url}")
        
        print("\n✓ All URLs are properly configured!")
        return True
    except Exception as e:
        print(f"✗ Error testing URLs: {e}")
        return False

if __name__ == "__main__":
    test_login_urls()