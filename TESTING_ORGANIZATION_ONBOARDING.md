# Testing Organization-Based Onboarding Functionality

## Overview
This document provides instructions for manually testing the organization-based onboarding functionality that has been implemented in the CompliEdge GRC Management System.

## Prerequisites
1. Django development server running (`python manage.py runserver`)
2. Database with proper migrations applied (when environment issues are resolved)
3. Admin user account created

## Test Cases

### 1. Admin Organization Creation

**Steps:**
1. Log in as an Admin user
2. Navigate to `/users/create_company/`
3. Enter a company name (e.g., "Test Organization")
4. Click "Create Company"
5. Verify that:
   - A new company is created in the database
   - A unique company code is automatically generated (8-character alphanumeric)
   - An invitation link is automatically generated
   - The company appears in the "Existing Companies" list
   - A "Manage Company & Invitations" link is available

### 2. Company Management and Invitation Links

**Steps:**
1. As an Admin, click on "Manage Company & Invitations" for a created company
2. Verify that:
   - Company details are displayed correctly
   - Company code is visible
   - No active invitations are listed (initially)
3. Click "Generate New Invitation Link"
4. Verify that:
   - A new invitation link is created
   - The link has a 7-day expiration
   - The link can be copied/shared
5. Click "Revoke Invitation" for the created link
6. Verify that:
   - The invitation is marked as inactive
   - It no longer appears in the active invitations list

### 3. Employee/Manager Registration via Company Code

**Steps:**
1. Log out as Admin (or use an incognito/private browser window)
2. Navigate to `/users/register/`
3. Verify that:
   - Clear instructions are displayed for Employees/Managers
   - The "Admin" role is not available in the role selection dropdown
4. Enter registration details:
   - Full name: "Test User"
   - Username: "testuser"
   - Email: "test@example.com"
   - Company code: (use code from step 1)
   - Role: "Employee" or "Manager"
   - Password: (create a strong password)
   - Confirm password: (match the password)
5. Check "I agree to the Terms of Service and Privacy Policy"
6. Click "Create Account"
7. Verify that:
   - Account is created successfully
   - User is redirected to the dashboard
   - User is linked to the correct company

### 4. Employee/Manager Registration via Invitation Link

**Steps:**
1. As an Admin, generate a new invitation link for a company
2. Copy the full invitation URL
3. Log out as Admin (or use an incognito/private browser window)
4. Navigate to the invitation URL
5. Verify that:
   - The invitation is valid
   - The company name is displayed
   - A "Continue to Registration" button is available
6. Click "Continue to Registration"
7. Verify that:
   - The registration page loads
   - The company code field is pre-filled and disabled
   - The company name is displayed in the page title
8. Complete registration as in Test Case 3
9. Verify successful registration and company linking

### 5. Invalid Invitation Link Handling

**Steps:**
1. Navigate to an invalid invitation URL (e.g., `/users/accept_invitation/invalid_token/`)
2. Verify that:
   - An error message is displayed: "This invitation link is invalid"
   - A "Back to Registration" link is available

### 6. Expired Invitation Link Handling

**Steps:**
1. As an Admin, generate a new invitation link
2. Manually modify the invitation's expiration date in the database to a past date
3. Navigate to the invitation URL
4. Verify that:
   - An error message is displayed: "This invitation link has expired or is no longer valid"
   - A "Back to Registration" link is available

## Expected Results

### Successful Operations
- Admins can create companies with unique codes
- Invitation links are generated automatically
- Employees/Managers can register using valid company codes
- Employees/Managers can register using valid invitation links
- Invitation links expire after 7 days
- Admins can revoke invitation links

### Error Handling
- Invalid company codes show clear error messages
- Invalid invitation links show clear error messages
- Expired invitation links show clear error messages
- Role selection is properly restricted during registration

## Troubleshooting

### If migrations cannot be applied
1. Ensure all migration files are present in the `ai/migrations/` directory
2. Check that the migration files have proper syntax
3. When environment issues are resolved, run:
   ```
   python manage.py migrate
   ```

### If the development server won't start
1. Check for any syntax errors in the code
2. Verify that all model relationships are correctly defined
3. Ensure the [AUTH_USER_MODEL](file:///C:/Users/dell/CompliEdge/compliedge/settings.py#L157-L157) setting points to 'users.User'

### If functionality doesn't work as expected
1. Check the browser console for JavaScript errors
2. Check the Django development server logs for Python errors
3. Verify that all template variables are correctly referenced
4. Ensure all URL patterns are properly defined

## Conclusion

The organization-based onboarding system provides a secure and organized way to manage user registration in the CompliEdge GRC Management System. Admins create organizations and generate invitation links, while Employees and Managers join via either company codes or invitation links. This approach ensures proper organization structure and security.