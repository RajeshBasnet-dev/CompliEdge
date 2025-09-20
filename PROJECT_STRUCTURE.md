# CompliEdge Project Structure

This document outlines the organized structure of the CompliEdge project after cleanup and restructuring.

## Directory Structure

```
CompliEdge/
├── compliedge/                 # Main Django project settings and configuration
│   ├── __init__.py
│   ├── settings.py             # Project settings
│   ├── urls.py                 # Main URL configuration
│   ├── views.py                # Main views
│   ├── wsgi.py                 # WSGI configuration
│   └── asgi.py                 # ASGI configuration
│
├── users/                      # User management application
│   ├── __init__.py
│   ├── admin.py                # Admin configuration
│   ├── apps.py                 # App configuration
│   ├── forms.py                # User forms
│   ├── models.py               # User models
│   ├── urls.py                 # User URLs
│   ├── views.py                # User views
│   ├── migrations/             # Database migrations
│   └── tests/                  # Unit tests
│
├── governance/                 # Governance management application
│   ├── __init__.py
│   ├── admin.py                # Admin configuration
│   ├── apps.py                 # App configuration
│   ├── forms.py                # Governance forms
│   ├── models.py               # Governance models
│   ├── urls.py                 # Governance URLs
│   ├── views.py                # Governance views
│   ├── migrations/             # Database migrations
│   └── tests/                  # Unit tests
│
├── risk/                       # Risk management application
│   ├── __init__.py
│   ├── admin.py                # Admin configuration
│   ├── apps.py                 # App configuration
│   ├── forms.py                # Risk forms
│   ├── models.py               # Risk models
│   ├── urls.py                 # Risk URLs
│   ├── views.py                # Risk views
│   └── migrations/             # Database migrations
│
├── compliance/                 # Compliance management application
│   ├── __init__.py
│   ├── admin.py                # Admin configuration
│   ├── apps.py                 # App configuration
│   ├── forms.py                # Compliance forms
│   ├── models.py               # Compliance models
│   ├── urls.py                 # Compliance URLs
│   ├── views.py                # Compliance views
│   └── migrations/             # Database migrations
│
├── dashboard/                  # Dashboard and analytics application
│   ├── __init__.py
│   ├── admin.py                # Admin configuration
│   ├── apps.py                 # App configuration
│   ├── models.py               # Dashboard models
│   ├── urls.py                 # Dashboard URLs
│   ├── views.py                # Dashboard views
│   └── migrations/             # Database migrations
│
├── templates/                  # HTML templates
│   ├── base.html               # Base template
│   ├── landing.html            # Landing page
│   ├── users/                  # User templates
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── profile.html
│   │   ├── password_reset.html
│   │   ├── password_reset_confirm.html
│   │   ├── password_reset_done.html
│   │   └── password_reset_complete.html
│   ├── governance/             # Governance templates
│   │   ├── policy_list.html
│   │   ├── policy_detail.html
│   │   └── policy_form.html
│   ├── compliance/             # Compliance templates
│   │   └── framework_list.html
│   ├── risk/                   # Risk templates
│   │   └── risk_list.html
│   └── dashboard/              # Dashboard templates
│       └── home.html
│
├── static/                     # Static files
│   ├── css/
│   │   └── custom.css          # Custom styles
│   └── js/
│       └── custom.js           # Custom JavaScript
│
├── media/                      # User-uploaded files (created at runtime)
│
├── docs/                       # Documentation
│   ├── api_endpoints.md
│   ├── database_schema.md
│   └── setup_guide.md
│
├── requirements.txt            # Python dependencies
├── manage.py                   # Django management script
├── README.md                   # Project documentation
├── PROJECT_STRUCTURE.md        # This file
├── initialize_data.py          # Sample data initialization script
├── make_migrations.py          # Migration creation script
├── migrate_db.py               # Database migration script
├── collect_static.py           # Static files collection script
├── run_tests.py                # Test runner script
├── check_structure.py          # Project structure validation script
├── verify_setup.py             # Environment verification script
└── project_summary.py          # Project information script
```

## Removed Files

The following unnecessary files have been removed:

1. `check_structure.bat` - Windows batch script
2. `init_db.bat` - Windows batch script
3. `project_summary.bat` - Windows batch script
4. `run_server.bat` - Windows batch script
5. `run_tests.bat` - Windows batch script
6. `verify_setup.bat` - Windows batch script

These batch files were redundant as we have Python scripts that provide the same functionality in a cross-platform manner.

## Key Improvements

1. **Cleaner Structure**: Removed unnecessary Windows-specific batch files
2. **Organized Templates**: Ensured all apps have proper template directories
3. **Static Files**: Created proper CSS and JavaScript files with modern styling
4. **Documentation**: Updated README.md and created this PROJECT_STRUCTURE.md file
5. **Dependencies**: Updated requirements.txt with proper version specifications
6. **Cross-Platform Compatibility**: Removed platform-specific scripts

## Development Scripts

All Python utility scripts remain available for development:

- `python initialize_data.py` - Initialize database with sample data
- `python make_migrations.py` - Create database migrations
- `python migrate_db.py` - Apply database migrations
- `python collect_static.py` - Collect static files
- `python run_tests.py` - Run test suite
- `python check_structure.py` - Verify project structure
- `python verify_setup.py` - Verify development environment
- `python project_summary.py` - Display project information

This structure provides a clean, maintainable, and scalable foundation for the CompliEdge GRC management system.