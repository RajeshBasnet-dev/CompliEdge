# Admin Onboarding Workflow

## Overview
This document describes the Admin onboarding workflow for the CompliEdge GRC Management System. It covers the dedicated Admin login page, role-based access controls, and administrative features.

## Admin Login Page

### Access
- URL: `/users/admin/login/`
- Only users with the `ADMIN` role can access this page
- Regular users attempting to access this page will be denied with an appropriate error message

### Features
- Professional and sleek login form styled with Tailwind CSS
- Email/Username and Password fields
- "Forgot Password?" link
- CSRF protection and HTTPS-ready setup
- Session timeout after 30 minutes of inactivity
- Remember me functionality

### Security
- Role-based access validation
- Strong password policies enforced
- Session management with configurable timeouts
- CSRF protection enabled by default

## Admin Dashboard

### Access
- URL: `/users/admin/dashboard/`
- Only accessible to authenticated Admin users
- Protected by `@admin_required` decorator

### Features
- System statistics overview:
  - Total users
  - Organizations
  - Active invitations
  - Admin actions
- Recent activity panels:
  - Recent user registrations
  - Recent organizations created
- Quick action buttons:
  - Create Organization
  - Create User
  - Manage Users
  - Governance
  - Risk Management
  - Compliance
  - System Settings
  - Notifications
  - Security

## Role-Based Access Control

### Roles
1. **Admin** - Full system access
2. **Manager** - Organization-level management
3. **Employee** - Basic user access
4. **Auditor** - Compliance and audit access

### Access Rules
- Admin users can access all system features
- Non-admin users are redirected when attempting to access Admin pages
- All Admin URLs are protected with `@admin_required` decorator
- Role validation occurs at both login and page access levels

## User Management

### Create Users
- Admins can create new users with any role
- User creation form includes:
  - Username
  - Email
  - Password
  - Role selection
  - Company assignment

### Manage Users
- View all users in the system
- Edit user details
- Deactivate users
- Assign/update roles
- Link users to organizations

## Organization Management

### Create Organizations
- Admins can create new organizations
- Organization creation requires:
  - Organization name
  - Admin user details (name, email, password)
- System automatically generates:
  - Unique company code
  - Join link for employees/managers

### Manage Organizations
- View all organizations
- Generate, copy, or revoke company codes
- Create and manage invitation links
- View organization details and statistics

## Security Features

### Session Management
- Sessions expire after 30 minutes of inactivity
- Sessions are destroyed on browser close
- Session data is saved on every request

### Password Policies
- Minimum length requirements
- Complexity validation
- Password change enforcement

### CSRF Protection
- All forms include CSRF tokens
- HTTPS-ready setup for production deployment

## UI/UX Features

### Admin Login Page
- Responsive design with Tailwind CSS
- Professional styling with gradient backgrounds
- Clear error messaging
- Security feature highlights
- Password visibility toggle

### Admin Dashboard
- Comprehensive statistics overview
- Recent activity tracking
- Quick action cards for common tasks
- Responsive layout for all device sizes
- Intuitive navigation

## Profile Management

### Profile Settings
- Update personal information
- Change profile picture
- Update company association
- Change password

### Logout
- Secure session termination
- Redirect to login page

## Implementation Details

### Views
- `AdminLoginView` - Custom LoginView for admin authentication
- `admin_dashboard` - Dashboard view with system statistics

### Templates
- `admin_login.html` - Dedicated admin login page
- `admin_dashboard.html` - Comprehensive admin dashboard

### URLs
- `/users/admin/login/` - Admin login page
- `/users/admin/dashboard/` - Admin dashboard

### Decorators
- `@admin_required` - Restricts access to Admin users only

## Testing

### Login Tests
- Valid admin credentials
- Invalid credentials
- Non-admin user attempting access
- Session timeout scenarios

### Dashboard Tests
- Access control verification
- Statistics display accuracy
- Navigation functionality
- Quick action button responses

## Deployment

### Production Considerations
- HTTPS enforcement
- Strong secret key management
- Database security
- Regular security updates
- Monitoring and logging

## Troubleshooting

### Common Issues
- Login denied for non-admin users
- Session timeout handling
- Password reset functionality
- Role assignment errors

### Support
For issues with the Admin onboarding workflow, contact the system administrator or development team.