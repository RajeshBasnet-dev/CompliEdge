# CompliEdge - Governance, Risk & Compliance Management System

CompliEdge is a cutting-edge, enterprise-grade GRC (Governance, Risk, Compliance) management system built with Django and modern web technologies. The system provides comprehensive tools for managing governance policies, identifying and mitigating risks, and ensuring compliance with regulatory frameworks.

## Project Structure

```
CompliEdge/
├── compliedge/          # Main Django project settings
├── users/              # User management app
├── governance/         # Policy and governance management
├── risk/               # Risk assessment and management
├── compliance/         # Compliance frameworks and requirements
├── dashboard/          # Main dashboard and analytics
├── ai/                 # AI-driven risk prediction and compliance checking
├── notifications/      # Smart notification system
├── workflow/           # Workflow and approval management
├── security/           # Security features (2FA, audit logs)
├── permissions/        # Role-based access control
├── templates/          # HTML templates
├── static/             # CSS, JavaScript, and static assets
├── media/              # User-uploaded files
├── docs/               # Documentation
├── requirements.txt    # Python dependencies
└── manage.py           # Django management script
```

## Key Features

- **User Management**: Multi-role system with Admin, Manager, Employee, and Auditor roles
- **Governance Module**: Policy creation, approval, and publishing with versioning
- **Risk Management**: Risk identification, scoring, and mitigation strategies
- **Compliance Management**: Compliance frameworks and automated checklists
- **Dashboard & Analytics**: Interactive dashboards with real-time data visualization
- **Notifications**: Email and in-app notifications
- **AI-Driven Insights**: Predictive analytics for risk assessment
- **Role-Based Access Control (RBAC)**: Fine-grained permissions for each user role
- **Workflow Management**: Multi-step approval processes for policies and risks
- **Security Features**: Two-factor authentication and comprehensive audit logs
- **Collaboration Tools**: Internal commenting system for policies, risks, and compliance items
- **Multi-Tenant Architecture**: Company-based access control with unique company codes
- **Profile Management**: User profiles with profile pictures and company information

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd CompliEdge
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run migrations:
   ```bash
   python manage.py migrate
   ```

5. Create a superuser:
   ```bash
   python manage.py createsuperuser
   ```

6. Run the development server:
   ```bash
   python manage.py runserver
   ```

## Usage

- Access the application at `http://127.0.0.1:8000/`
- Admin interface available at `http://127.0.0.1:8000/admin/`
- Login with the superuser credentials created in step 5

### User Registration and Company Access

1. **Company Setup**: An administrator must first create companies in the system
2. **Employee Registration**: New employees register using:
   - Personal information (Name, Email, Password)
   - Company Code (mandatory field provided by their organization)
3. **Role Assignment**: Users are assigned roles (Employee, Manager, Admin, Auditor)
4. **Access Control**: Users can only access data related to their company

### Role-Based Access Control

- **Admin**: Full system access, company management, user administration
- **Manager**: Company-specific management, policy approval, risk assessment
- **Employee**: Basic access to policies, risks, and compliance items for their company
- **Auditor**: Read-only access to compliance and audit information

## Development Scripts

- `python make_migrations.py` - Create database migrations
- `python migrate_db.py` - Apply database migrations
- `python collect_static.py` - Collect static files
- `python run_tests.py` - Run test suite
- `python check_structure.py` - Verify project structure
- `python verify_setup.py` - Verify development environment
- `python project_summary.py` - Display project information
- `python generate_presentation.py` - Generate PowerPoint presentation
- `python test_ai_features.py` - Test AI features and notifications
- `python run_management_commands.py` - Run all management commands

## Management Commands

- `python manage.py send_smart_notifications` - Send smart notifications for compliance issues, risks, and approvals

## Technologies Used

- **Backend**: Django 4.x, Python 3.8+
- **Frontend**: HTML5, Tailwind CSS, JavaScript, Chart.js
- **Database**: SQLite (default), PostgreSQL (recommended for production)
- **Authentication**: Django's built-in authentication system
- **Security**: Two-factor authentication (pyotp, qrcode)
- **AI/ML**: Rule-based logic for risk prediction
- **Presentation**: PowerPoint generation (python-pptx)
- **Static Files**: Custom CSS and JavaScript

## Security Features

- **Password Security**: Django's built-in password hashing
- **Session Management**: Secure session handling with proper logout
- **Company Isolation**: Multi-tenant architecture prevents data leakage
- **Role-Based Access**: Fine-grained permissions for each user role
- **Audit Logging**: Comprehensive tracking of system activities
- **Two-Factor Authentication**: Optional 2FA for enhanced security

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a pull request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.