#!/usr/bin/env python
"""
Script to verify that all required files for CompliEdge have been created
"""

import os

def verify_files():
    """Verify that all required files exist"""
    required_files = [
        # Project root files
        'manage.py',
        'requirements.txt',
        'README.md',
        'LICENSE',
        '.gitignore',
        
        # Project settings
        'compliedge/__init__.py',
        'compliedge/settings.py',
        'compliedge/urls.py',
        'compliedge/wsgi.py',
        'compliedge/asgi.py',
        'compliedge/views.py',
        
        # Apps
        'users/__init__.py',
        'users/models.py',
        'users/views.py',
        'users/forms.py',
        'users/urls.py',
        'users/admin.py',
        'users/apps.py',
        'users/migrations/__init__.py',
        'users/migrations/0001_initial.py',
        'users/tests/__init__.py',
        'users/tests/test_models.py',
        
        'governance/__init__.py',
        'governance/models.py',
        'governance/views.py',
        'governance/forms.py',
        'governance/urls.py',
        'governance/admin.py',
        'governance/apps.py',
        'governance/migrations/__init__.py',
        'governance/migrations/0001_initial.py',
        'governance/tests/__init__.py',
        'governance/tests/test_models.py',
        
        'risk/__init__.py',
        'risk/models.py',
        'risk/views.py',
        'risk/forms.py',
        'risk/urls.py',
        'risk/admin.py',
        'risk/apps.py',
        'risk/migrations/__init__.py',
        'risk/migrations/0001_initial.py',
        
        'compliance/__init__.py',
        'compliance/models.py',
        'compliance/views.py',
        'compliance/forms.py',
        'compliance/urls.py',
        'compliance/admin.py',
        'compliance/apps.py',
        'compliance/migrations/__init__.py',
        'compliance/migrations/0001_initial.py',
        
        'dashboard/__init__.py',
        'dashboard/models.py',
        'dashboard/views.py',
        'dashboard/urls.py',
        'dashboard/admin.py',
        'dashboard/apps.py',
        'dashboard/migrations/__init__.py',
        'dashboard/migrations/0001_initial.py',
        
        # Templates
        'templates/base.html',
        'templates/landing.html',
        'templates/dashboard/home.html',
        'templates/users/login.html',
        'templates/users/register.html',
        'templates/governance/policy_list.html',
        'templates/governance/policy_detail.html',
        'templates/governance/policy_form.html',
        
        # Static files
        'static/css/custom.css',
        'static/js/custom.js',
        
        # Scripts
        'initialize_data.py',
        'run_server.py',
        'run_tests.py',
        'collect_static.py',
        'make_migrations.py',
        'migrate_db.py',
        'create_superuser.py',
        'check_structure.py',
        'project_summary.py',
        
        # Batch files
        'run_server.bat',
        'run_tests.bat',
        'init_db.bat',
        'check_structure.bat',
        'project_summary.bat',
        
        # Documentation
        'docs/setup_guide.md',
        'docs/api_endpoints.md',
        'docs/database_schema.md',
    ]
    
    missing_files = []
    existing_files = []
    
    for file_path in required_files:
        if os.path.exists(file_path):
            existing_files.append(file_path)
        else:
            missing_files.append(file_path)
    
    print("=" * 60)
    print("COMPLIEDGE SETUP VERIFICATION")
    print("=" * 60)
    print()
    
    print(f"Total required files: {len(required_files)}")
    print(f"Files found: {len(existing_files)}")
    print(f"Files missing: {len(missing_files)}")
    print()
    
    if missing_files:
        print("MISSING FILES:")
        print("-" * 15)
        for file_path in missing_files:
            print(f"  - {file_path}")
        print()
        print("Setup is INCOMPLETE. Please create the missing files.")
    else:
        print("All required files have been created!")
        print()
        print("NEXT STEPS:")
        print("-" * 12)
        print("1. Create a virtual environment: python -m venv venv")
        print("2. Activate the virtual environment:")
        print("   - Windows: venv\\Scripts\\activate")
        print("   - macOS/Linux: source venv/bin/activate")
        print("3. Install dependencies: pip install -r requirements.txt")
        print("4. Run database migrations: python migrate_db.py")
        print("5. Create a superuser: python create_superuser.py")
        print("6. Load sample data: python initialize_data.py")
        print("7. Start the development server: python run_server.py")
        print()
        print("Setup is COMPLETE! You can now run the application.")
    
    print("=" * 60)

if __name__ == '__main__':
    verify_files()