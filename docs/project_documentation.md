# CompliEdge - GRC Management System

## Overview

CompliEdge is a cutting-edge, enterprise-grade Governance, Risk & Compliance (GRC) management system built with Django for the backend and Tailwind CSS for the frontend. The system provides a comprehensive platform for managing governance policies, identifying and mitigating risks, and ensuring compliance with regulatory frameworks.

## Features

### Core Modules

1. **Governance**
   - Policy creation and management
   - Version control for policies
   - Approval workflows
   - Policy documentation

2. **Risk Management**
   - Risk identification and assessment
   - Risk categorization
   - Mitigation planning
   - Risk monitoring and reporting

3. **Compliance**
   - Framework management (GDPR, ISO standards, etc.)
   - Compliance checklists
   - Audit management
   - Compliance reporting

### Advanced Features

1. **AI-driven Risk Prediction**
   - Predicts potential risks based on historical data
   - Uses rule-based logic for risk assessment
   - Provides recommendations for risk mitigation

2. **Automated Compliance Checks**
   - Automatically flags non-compliant policies or overdue tasks
   - Generates compliance scores
   - Identifies overdue compliance items

3. **Smart Notifications**
   - Email and in-app alerts for high-risk items
   - Notifications for overdue policies and pending approvals
   - Priority-based notification system

4. **Interactive Dashboard & Analytics**
   - Role-specific dashboards
   - Real-time charts and visualizations
   - Risk trend analysis
   - Compliance metrics

5. **Role-based Access Control (RBAC)**
   - Four roles: Admin, Manager, Auditor, Employee
   - Fine-grained permissions for each role
   - Secure access control

6. **Workflow & Collaboration**
   - Multi-step approval processes
   - Version control for policies
   - Internal commenting system
   - Collaboration tools

7. **Security & Professional Features**
   - Two-factor authentication (2FA)
   - Audit logs for all system activities
   - Responsive Tailwind CSS UI
   - Professional, enterprise-grade design

## Technical Architecture

### Backend
- **Framework**: Django 4.x
- **Database**: SQLite (development) / PostgreSQL (production)
- **Authentication**: Django built-in authentication
- **Permissions**: Custom RBAC implementation

### Frontend
- **Styling**: Tailwind CSS
- **Charts**: Chart.js
- **Icons**: Font Awesome
- **Responsive Design**: Mobile-first approach

### AI Components
- **Risk Prediction**: Rule-based logic with historical data analysis
- **Compliance Checking**: Automated compliance assessment
- **Notifications**: Smart notification system

### Security Features
- **2FA**: Two-factor authentication for admins and managers
- **Audit Logs**: Comprehensive logging of all system activities
- **Role-based Access**: Secure access control based on user roles

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd CompliEdge
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Run migrations:
   ```
   python manage.py migrate
   ```

5. Create a superuser:
   ```
   python manage.py createsuperuser
   ```

6. Initialize sample data:
   ```
   python initialize_data.py
   ```

7. Run the development server:
   ```
   python manage.py runserver
   ```

## Usage

### User Roles

1. **Admin**
   - Full system access
   - User management
   - System configuration
   - All policy and risk management capabilities

2. **Manager**
   - Policy creation and editing within their scope
   - Risk management and mitigation
   - Team compliance monitoring
   - Dashboard access for their team

3. **Auditor**
   - Read-only access to policies and frameworks
   - Audit conducting and reporting
   - Risk report viewing
   - Commenting capabilities

4. **Employee**
   - Policy viewing relevant to their role
   - Risk observation submission
   - Policy acknowledgment
   - Limited dashboard access

### Key Workflows

1. **Policy Management**
   - Create new policies
   - Submit for approval
   - Track approval workflow
   - Publish approved policies

2. **Risk Management**
   - Identify new risks
   - Assess risk likelihood and impact
   - Assign mitigation owners
   - Monitor risk status

3. **Compliance Management**
   - Create compliance frameworks
   - Define compliance requirements
   - Assign checklists to users
   - Conduct compliance audits

## API Endpoints

### AI Features
- `/ai/risk-predictions/` - View AI-generated risk predictions
- `/ai/api/risk-predictions/` - API endpoint for risk predictions (JSON)
- `/ai/compliance-report/` - View automated compliance report
- `/ai/api/compliance-report/` - API endpoint for compliance report (JSON)

### Notifications
- `/notifications/` - View user notifications
- `/notifications/<id>/mark-as-read/` - Mark notification as read
- `/notifications/mark-all-as-read/` - Mark all notifications as read
- `/notifications/<id>/delete/` - Delete a notification

## Management Commands

- `python manage.py send_smart_notifications` - Send smart notifications for compliance issues, risks, and approvals
- `python manage.py collectstatic` - Collect static files
- `python manage.py migrate` - Run database migrations

## Testing

The system includes comprehensive unit tests for all modules:

- RBAC permissions testing
- AI module functionality testing
- Notification system testing
- Workflow management testing

Run tests with:
```
python manage.py test
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support, please contact the development team or open an issue in the repository.