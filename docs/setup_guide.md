# CompliEdge Setup Guide

## Prerequisites

- Python 3.8 or higher
- Django 4.0 or higher
- Virtual environment tool (venv or virtualenv)

## Installation Steps

### 1. Clone the Repository

```bash
git clone <repository-url>
cd compliedge
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Database Setup

The project uses SQLite as the default database for development. To initialize the database:

```bash
python manage.py migrate
```

### 5. Create a Superuser

```bash
python manage.py createsuperuser
```

Follow the prompts to create an administrative user.

### 6. Load Sample Data (Optional)

To load sample data for testing:

```bash
python initialize_data.py
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser to access the application.

## Project Structure

```
compliedge/
├── compliedge/          # Main project settings
├── users/              # User management app
├── governance/         # Governance module
├── risk/               # Risk management module
├── compliance/         # Compliance management module
├── dashboard/          # Dashboard and analytics
├── templates/          # HTML templates
├── static/             # Static files (CSS, JS, images)
├── media/              # Uploaded media files
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

## Key Features

### User Management
- Multi-role system (Admin, Manager, Employee, Auditor)
- Profile management
- Role-based access control

### Governance Module
- Policy creation and management
- Version control
- Document attachments
- Commenting system

### Risk Management
- Risk identification and assessment
- Risk scoring and prioritization
- Mitigation planning
- AI-assisted risk prediction

### Compliance Management
- Framework management (ISO, GDPR, etc.)
- Compliance checklists
- Audit tracking
- Automated reminders

### Dashboard & Analytics
- Interactive charts and graphs
- Key metrics overview
- Exportable reports

## Customization

### Adding New Modules
1. Create a new Django app: `python manage.py startapp <app_name>`
2. Add the app to `INSTALLED_APPS` in `settings.py`
3. Define models in `models.py`
4. Create views in `views.py`
5. Set up URL routing in `urls.py`
6. Create templates in the `templates/<app_name>/` directory

### Customizing the UI
- Modify templates in the `templates/` directory
- Update styles in `static/css/custom.css`
- Add JavaScript functionality in `static/js/custom.js`

## Testing

To run tests:

```bash
python manage.py test
```

## Deployment

For production deployment, consider:

1. Using a production database (PostgreSQL, MySQL)
2. Setting up a proper web server (Nginx, Apache)
3. Configuring environment variables for sensitive settings
4. Setting up static file serving
5. Implementing proper security measures

## Troubleshooting

### Common Issues

1. **Module not found errors**: Ensure you've activated your virtual environment and installed all dependencies.

2. **Database migration issues**: Try running `python manage.py migrate --run-syncdb`.

3. **Static files not loading**: Run `python manage.py collectstatic` in production.

### Getting Help

For issues not covered in this guide, please:
1. Check the Django documentation
2. Review error messages in the console
3. Search for similar issues in community forums