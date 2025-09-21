# CompliEdge Email Configuration Instructions

## Overview
This document explains how to configure Gmail SMTP for sending emails in the CompliEdge Django project. The configuration supports sending emails for:

- Policy approvals
- Risk alerts
- Compliance notifications
- Invite links or join codes

## Prerequisites

1. A Gmail account (in this case: basnetrajesh245@gmail.com)
2. Gmail App Password (pldx uzfv nsel lckc)

## Setup Instructions

### 1. Install Required Package

The `python-decouple` package is used to manage environment variables:

```bash
pip install python-decouple
```

This is already included in the [requirements.txt](file:///c%3A/Users/dell/CompliEdge/requirements.txt) file.

### 2. Create .env File

Create a `.env` file in the project root directory with your Gmail credentials:

```bash
cp .env.example .env
```

Then edit the `.env` file and update it with your credentials:

```
EMAIL_HOST_USER=basnetrajesh245@gmail.com
EMAIL_HOST_PASSWORD=pldx uzfv nsel lckc
```

### 3. Security Best Practices

1. **Never commit .env file to version control**
   - The `.env` file is already added to `.gitignore`
   - Never share your `.env` file or credentials

2. **Use App Passwords**
   - For Gmail, use App Passwords instead of your regular password
   - This is more secure and can be revoked independently

3. **Environment-specific Configuration**
   - Use different `.env` files for development, staging, and production
   - Example: `.env.development`, `.env.production`

### 4. Configuration Details

The email configuration in [settings.py](file:///c%3A/Users/dell/CompliEdge/compliedge/settings.py) includes:

```python
# Email settings
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_USE_SSL = False
EMAIL_HOST_USER = config('EMAIL_HOST_USER', default='basnetrajesh245@gmail.com')
EMAIL_HOST_PASSWORD = config('EMAIL_HOST_PASSWORD', default='pldx uzfv nsel lckc')
DEFAULT_FROM_EMAIL = EMAIL_HOST_USER
```

### 5. Testing Email Configuration

#### Using Management Command

Run the test email command:

```bash
python manage.py test_email recipient@example.com
```

#### Using Django Shell

Test via Django shell:

```bash
python manage.py shell
```

```python
from notifications.email_utils import send_test_email
send_test_email('recipient@example.com')
```

#### Using Web Interface

If you have admin access, you can use the web interface to send a test email.

### 6. Email Functions

The following email functions are available in `notifications.email_utils`:

- `send_test_email()` - Send a test email
- `send_policy_approval_email()` - Send policy approval notifications
- `send_risk_alert_email()` - Send risk alerts
- `send_compliance_notification_email()` - Send compliance notifications
- `send_invitation_email()` - Send user invitations

### 7. Usage Examples

#### Sending a Test Email

```python
from notifications.email_utils import send_test_email

success, message = send_test_email('recipient@example.com')
if success:
    print("Email sent successfully!")
else:
    print(f"Failed to send email: {message}")
```

#### Sending a Policy Approval Email

```python
from notifications.email_utils import send_policy_approval_email

# Assuming you have a policy approval ID
approval_id = 1
recipient_email = 'approver@example.com'
send_policy_approval_email(approval_id, recipient_email)
```

### 8. Troubleshooting

#### Common Issues

1. **Authentication Failed**
   - Check that your Gmail App Password is correct
   - Ensure 2-Factor Authentication is enabled on your Gmail account

2. **SMTP Connection Issues**
   - Verify that your internet connection is working
   - Check Gmail SMTP settings (smtp.gmail.com:587)

3. **Email Not Received**
   - Check spam/junk folders
   - Verify recipient email address is correct

#### Debugging

Enable Django email debugging by adding to your [settings.py](file:///c%3A/Users/dell/CompliEdge/compliedge/settings.py):

```python
# For development only - prints emails to console instead of sending
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

## Additional Resources

- [Django Email Documentation](https://docs.djangoproject.com/en/stable/topics/email/)
- [Gmail SMTP Settings](https://support.google.com/mail/answer/7126229)