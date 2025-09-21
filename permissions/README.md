# Role-Based Access Control (RBAC) Implementation

This module implements a comprehensive Role-Based Access Control system for the CompliEdge application.

## Roles and Permissions

### Admin
- Full access to the system
- Can create, edit, delete users and assign roles
- Can create/edit/delete policies
- Can add compliance frameworks
- Can define, add, and score risks
- Can approve workflows and manage system settings
- Can view all dashboards and reports

### Manager
- Can create and edit policies within their scope/department
- Can add risks and mitigation plans
- Can monitor compliance checklists for their team
- Can view dashboards and reports for their team
- Cannot manage users or system-wide settings

### Auditor
- Read-only access to policies, frameworks, and risk reports
- Can conduct audits and log findings
- Can provide comments or suggestions
- Cannot approve workflows or modify frameworks

### Employee
- Can view policies relevant to their role
- Can submit risk observations or compliance feedback
- Can acknowledge policies
- Cannot create policies, frameworks, or risks

## Implementation Components

### Decorators
- `role_required(allowed_roles)`: Restricts access based on user roles
- `admin_required`: Restricts access to Admin users only
- `manager_required`: Restricts access to Manager and Admin users
- `auditor_required`: Restricts access to Auditor, Manager and Admin users
- `employee_required`: Restricts access to all authenticated users

### Mixins
- `RoleRequiredMixin`: Base mixin for class-based views
- `AdminRequiredMixin`: Restricts access to Admin users only
- `ManagerRequiredMixin`: Restricts access to Manager and Admin users
- `AuditorRequiredMixin`: Restricts access to Auditor, Manager and Admin users
- `EmployeeRequiredMixin`: Restricts access to all authenticated users

### Utilities
- `can_manage_users(user)`: Check if user can manage users
- `can_manage_policies(user)`: Check if user can manage policies
- `can_manage_compliance_frameworks(user)`: Check if user can manage compliance frameworks
- `can_define_risks(user)`: Check if user can define risks
- `can_approve_workflows(user)`: Check if user can approve workflows
- `can_conduct_audits(user)`: Check if user can conduct audits
- `can_submit_risk_observations(user)`: Check if user can submit risk observations
- `can_acknowledge_policies(user)`: Check if user can acknowledge policies
- `get_user_permissions(user)`: Get all permissions for a user based on their role

## Usage

### Function-Based Views
```python
from permissions.decorators import admin_required, manager_required

@admin_required
def admin_view(request):
    # Only accessible by Admin users
    pass

@manager_required
def manager_view(request):
    # Accessible by Manager and Admin users
    pass
```

### Class-Based Views
```python
from permissions.mixins import AdminRequiredMixin, ManagerRequiredMixin

class AdminView(AdminRequiredMixin, View):
    # Only accessible by Admin users
    pass

class ManagerView(ManagerRequiredMixin, View):
    # Accessible by Manager and Admin users
    pass
```

### Template Usage
In templates, you can check user roles to show/hide elements:
```html
{% if user.role == 'ADMIN' %}
    <!-- Admin-only content -->
{% endif %}

{% if user.role == 'ADMIN' or user.role == 'MANAGER' %}
    <!-- Admin and Manager content -->
{% endif %}
```

## Testing
Unit tests are provided in the `tests` directory to verify:
- Decorator functionality
- Mixin functionality
- Utility functions
- View permissions

Run tests with:
```bash
python manage.py test permissions
```