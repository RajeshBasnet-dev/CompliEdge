#!/usr/bin/env python
"""
Test script to verify organization-based onboarding functionality
"""

import os
import sys
import django
from django.conf import settings

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'compliedge.settings')
django.setup()

from users.models import User, Company, Invitation

def test_organization_onboarding():
    """Test the organization-based onboarding functionality"""
    print("Testing organization-based onboarding functionality...")
    
    # Test 1: Create a company (simulating admin action)
    print("\n1. Creating a company...")
    try:
        company = Company.objects.create(
            company_name="Test Company"
        )
        print(f"   Company created: {company.company_name} with code: {company.company_code}")
    except Exception as e:
        print(f"   Error creating company: {e}")
        return
    
    # Test 2: Verify company code uniqueness
    print("\n2. Verifying company code uniqueness...")
    try:
        # Try to create another company with the same name (should work)
        company2 = Company.objects.create(
            company_name="Test Company 2"
        )
        print(f"   Second company created: {company2.company_name} with code: {company2.company_code}")
        print(f"   Codes are unique: {company.company_code != company2.company_code}")
    except Exception as e:
        print(f"   Error creating second company: {e}")
        return
    
    # Test 3: Create an invitation
    print("\n3. Creating an invitation...")
    try:
        invitation = Invitation.objects.create(
            company=company
        )
        print(f"   Invitation created with token: {invitation.token}")
        print(f"   Invitation URL: {invitation.get_absolute_url()}")
        print(f"   Invitation is valid: {invitation.is_valid()}")
    except Exception as e:
        print(f"   Error creating invitation: {e}")
        return
    
    # Test 4: Test invitation validation
    print("\n4. Testing invitation validation...")
    try:
        # Test valid invitation
        retrieved_invitation = Invitation.objects.get(token=invitation.token)
        print(f"   Retrieved invitation is valid: {retrieved_invitation.is_valid()}")
        
        # Test invalid invitation (non-existent token)
        try:
            invalid_invitation = Invitation.objects.get(token="invalid_token")
        except Invitation.DoesNotExist:
            print("   Correctly identified invalid token")
    except Exception as e:
        print(f"   Error testing invitation validation: {e}")
        return
    
    print("\nAll tests completed successfully!")

if __name__ == "__main__":
    test_organization_onboarding()