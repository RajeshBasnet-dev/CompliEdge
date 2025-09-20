#!/usr/bin/env python
"""
Script to initialize the database with sample data for CompliEdge
"""

import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'compliedge.settings')
django.setup()

from django.contrib.auth import get_user_model
from governance.models import Policy
from risk.models import RiskCategory
from compliance.models import ComplianceFramework, ComplianceRequirement
from risk.models import Risk
from compliance.models import ComplianceChecklist

User = get_user_model()

def create_sample_users():
    """Create sample users with different roles"""
    print("Creating sample users...")
    
    # Admin user
    admin, created = User.objects.get_or_create(
        username='admin',
        defaults={
            'email': 'admin@compliedge.com',
            'first_name': 'System',
            'last_name': 'Administrator',
            'role': User.Role.ADMIN,
            'is_staff': True,
            'is_superuser': True
        }
    )
    if created:
        admin.set_password('admin123')
        admin.save()
    
    # Manager user
    manager, created = User.objects.get_or_create(
        username='manager',
        defaults={
            'email': 'manager@compliedge.com',
            'first_name': 'John',
            'last_name': 'Manager',
            'role': User.Role.MANAGER
        }
    )
    if created:
        manager.set_password('manager123')
        manager.save()
    
    # Employee user
    employee, created = User.objects.get_or_create(
        username='employee',
        defaults={
            'email': 'employee@compliedge.com',
            'first_name': 'Jane',
            'last_name': 'Employee',
            'role': User.Role.EMPLOYEE
        }
    )
    if created:
        employee.set_password('employee123')
        employee.save()
    
    # Auditor user
    auditor, created = User.objects.get_or_create(
        username='auditor',
        defaults={
            'email': 'auditor@compliedge.com',
            'first_name': 'Bob',
            'last_name': 'Auditor',
            'role': User.Role.AUDITOR
        }
    )
    if created:
        auditor.set_password('auditor123')
        auditor.save()
    
    print("Sample users created successfully!")
    return admin, manager, employee, auditor

def create_sample_policies(admin):
    """Create sample policies"""
    print("Creating sample policies...")
    
    policy1, created = Policy.objects.get_or_create(
        title='Data Protection Policy',
        defaults={
            'description': 'Policy for protecting sensitive data',
            'content': '''This policy outlines the procedures and responsibilities for protecting sensitive data within the organization.

1. Data Classification
2. Access Controls
3. Data Encryption
4. Incident Response
5. Training and Awareness''',
            'version': '1.0',
            'status': Policy.Status.PUBLISHED,
            'created_by': admin,
            'approved_by': admin
        }
    )
    
    policy2, created = Policy.objects.get_or_create(
        title='Acceptable Use Policy',
        defaults={
            'description': 'Policy for acceptable use of company resources',
            'content': '''This policy defines the acceptable use of company resources including computers, networks, and other equipment.

1. Purpose and Scope
2. Authorized Users
3. Prohibited Activities
4. Personal Use
5. Security Measures
6. Violations and Consequences''',
            'version': '2.1',
            'status': Policy.Status.APPROVED,
            'created_by': admin
        }
    )
    
    print("Sample policies created successfully!")
    return policy1, policy2

def create_sample_risk_categories():
    """Create sample risk categories"""
    print("Creating sample risk categories...")
    
    category1, created = RiskCategory.objects.get_or_create(
        name='Cybersecurity',
        defaults={
            'description': 'Risks related to information security and cyber threats'
        }
    )
    
    category2, created = RiskCategory.objects.get_or_create(
        name='Compliance',
        defaults={
            'description': 'Risks related to regulatory and legal compliance'
        }
    )
    
    category3, created = RiskCategory.objects.get_or_create(
        name='Operational',
        defaults={
            'description': 'Risks related to business operations and processes'
        }
    )
    
    print("Sample risk categories created successfully!")
    return category1, category2, category3

def create_sample_risks(admin, categories):
    """Create sample risks"""
    print("Creating sample risks...")
    
    risk1, created = Risk.objects.get_or_create(
        title='Data Breach Risk',
        defaults={
            'description': 'Risk of unauthorized access to sensitive customer data',
            'category': categories[0],
            'owner': admin,
            'identified_by': admin,
            'likelihood': 3,
            'impact': 5,
            'mitigation_plan': 'Implement multi-factor authentication and regular security audits',
            'status': Risk.Status.ASSESSED,
            'priority': Risk.Priority.HIGH
        }
    )
    
    risk2, created = Risk.objects.get_or_create(
        title='GDPR Compliance Risk',
        defaults={
            'description': 'Risk of non-compliance with GDPR regulations',
            'category': categories[1],
            'owner': admin,
            'identified_by': admin,
            'likelihood': 2,
            'impact': 4,
            'mitigation_plan': 'Conduct regular GDPR training and update privacy policies',
            'status': Risk.Status.MONITORING,
            'priority': Risk.Priority.MEDIUM
        }
    )
    
    print("Sample risks created successfully!")
    return risk1, risk2

def create_sample_compliance_frameworks():
    """Create sample compliance frameworks"""
    print("Creating sample compliance frameworks...")
    
    framework1, created = ComplianceFramework.objects.get_or_create(
        name='General Data Protection Regulation',
        defaults={
            'description': 'EU regulation on data protection and privacy',
            'abbreviation': 'GDPR'
        }
    )
    
    framework2, created = ComplianceFramework.objects.get_or_create(
        name='ISO 27001',
        defaults={
            'description': 'International standard for information security management',
            'abbreviation': 'ISO27001'
        }
    )
    
    print("Sample compliance frameworks created successfully!")
    return framework1, framework2

def create_sample_compliance_requirements(frameworks):
    """Create sample compliance requirements"""
    print("Creating sample compliance requirements...")
    
    req1, created = ComplianceRequirement.objects.get_or_create(
        framework=frameworks[0],
        clause='Article 30',
        defaults={
            'title': 'Records of processing activities',
            'description': 'Maintain records of processing activities under responsibility of the controller'
        }
    )
    
    req2, created = ComplianceRequirement.objects.get_or_create(
        framework=frameworks[1],
        clause='A.8.1',
        defaults={
            'title': 'Inventory of information assets',
            'description': 'Information assets shall be identified and documented'
        }
    )
    
    print("Sample compliance requirements created successfully!")
    return req1, req2

def main():
    """Main function to initialize all sample data"""
    print("Initializing CompliEdge sample data...")
    
    # Create users
    admin, manager, employee, auditor = create_sample_users()
    
    # Create policies
    policy1, policy2 = create_sample_policies(admin)
    
    # Create risk categories
    categories = create_sample_risk_categories()
    
    # Create risks
    risks = create_sample_risks(admin, categories)
    
    # Create compliance frameworks
    frameworks = create_sample_compliance_frameworks()
    
    # Create compliance requirements
    requirements = create_sample_compliance_requirements(frameworks)
    
    print("Sample data initialization completed successfully!")

if __name__ == '__main__':
    main()