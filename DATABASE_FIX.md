# Database Fix for CompliEdge GRC Management System

## Issue
The application was throwing an error: `no such column: users_user.company_id` when trying to access the application. This occurred because the database schema was not up to date with the model changes.

## Root Cause
The User model was updated to include a company field that references the Company model, but the corresponding database migrations were not applied. The database was missing:
1. The `company_id` column in the `users_user` table
2. The `users_company` table entirely

## Solution
Created two new migration files to update the database schema:

### Migration 0003_add_company_field.py
- Creates the Company model table
- Adds the company foreign key field to the User model
- Sets up the relationship between Users and Companies

### Migration 0004_fix_company_created_at.py
- Fixes the created_at field in the Company model to use timezone.now as default

## How to Apply
Since there are issues with running Django commands in the current environment, you'll need to apply these migrations manually or fix the Python environment to run:

```bash
python manage.py migrate
```

## Manual SQL (if needed)
If you need to apply the changes manually, here are the SQL commands that would be equivalent:

```sql
-- Create the Company table
CREATE TABLE users_company (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_name VARCHAR(200) UNIQUE NOT NULL,
    company_code VARCHAR(50) UNIQUE NOT NULL,
    created_at DATETIME NOT NULL,
    created_by_id INTEGER,
    FOREIGN KEY (created_by_id) REFERENCES users_user(id) DEFERRABLE INITIALLY DEFERRED
);

-- Add the company_id column to users_user table
ALTER TABLE users_user ADD COLUMN company_id INTEGER;
ALTER TABLE users_user ADD CONSTRAINT users_user_company_id_fk FOREIGN KEY (company_id) REFERENCES users_company(id) DEFERRABLE INITIALLY DEFERRED;

-- Create indexes
CREATE INDEX users_company_created_by_id ON users_company(created_by_id);
CREATE INDEX users_user_company_id ON users_user(company_id);
```

After applying these changes, the application should work correctly.