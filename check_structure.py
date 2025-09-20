#!/usr/bin/env python
"""
Script to check the CompliEdge project structure
"""

import os

def check_project_structure():
    """Check if all required files and directories exist"""
    required_paths = [
        'compliedge',
        'users',
        'governance',
        'risk',
        'compliance',
        'dashboard',
        'templates',
        'static',
        'media',
        'manage.py',
        'requirements.txt',
        'README.md',
        'compliedge/settings.py',
        'compliedge/urls.py',
        'compliedge/wsgi.py',
        'compliedge/asgi.py',
    ]
    
    missing_paths = []
    
    for path in required_paths:
        if not os.path.exists(path):
            missing_paths.append(path)
    
    if missing_paths:
        print("Missing required paths:")
        for path in missing_paths:
            print(f"  - {path}")
        return False
    else:
        print("All required paths exist!")
        return True

def check_app_structure(app_name):
    """Check if a Django app has the required structure"""
    required_files = [
        f'{app_name}/models.py',
        f'{app_name}/views.py',
        f'{app_name}/urls.py',
        f'{app_name}/forms.py',
        f'{app_name}/admin.py',
        f'{app_name}/apps.py',
        f'{app_name}/__init__.py',
        f'{app_name}/migrations/__init__.py',
    ]
    
    missing_files = []
    
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
    
    if missing_files:
        print(f"Missing files in {app_name}:")
        for file_path in missing_files:
            print(f"  - {file_path}")
        return False
    else:
        print(f"All required files exist in {app_name}!")
        return True

def main():
    """Main function to check the entire project structure"""
    print("Checking CompliEdge project structure...")
    print("=" * 50)
    
    # Check main project structure
    check_project_structure()
    
    print()
    
    # Check each app structure
    apps = ['users', 'governance', 'risk', 'compliance', 'dashboard']
    for app in apps:
        check_app_structure(app)
    
    print()
    print("Structure check completed!")

if __name__ == '__main__':
    main()