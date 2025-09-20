# CompliEdge Database Schema

## Overview

This document describes the database schema for the CompliEdge GRC management system. The schema is designed to support all core modules: User Management, Governance, Risk Management, and Compliance.

## Entity Relationship Diagram

```mermaid
erDiagram
    USER ||--o{ USER_PROFILE : has
    USER ||--o{ POLICY : creates
    USER ||--o{ POLICY : approves
    USER ||--o{ RISK : owns
    USER ||--o{ RISK : identifies
    USER ||--o{ RISK : mitigates
    USER ||--o{ RISK_REVIEW : reviews
    USER ||--o{ COMPLIANCE_CHECKLIST : assigned
    USER ||--o{ COMPLIANCE_AUDIT : conducts
    
    POLICY ||--o{ POLICY_DOCUMENT : contains
    POLICY ||--o{ POLICY_COMMENT : has
    
    RISK ||--|| RISK_CATEGORY : belongs_to
    RISK ||--o{ RISK_MITIGATION : has
    RISK ||--o{ RISK_REVIEW : has
    
    COMPLIANCE_FRAMEWORK ||--o{ COMPLIANCE_REQUIREMENT : contains
    COMPLIANCE_REQUIREMENT ||--o{ COMPLIANCE_CHECKLIST : requires
    COMPLIANCE_FRAMEWORK ||--o{ COMPLIANCE_AUDIT : framework
    
    USER {
        int id PK
        string username
        string first_name
        string last_name
        string email
        string password
        datetime date_joined
        boolean is_active
        boolean is_staff
        boolean is_superuser
        string role
        string phone
        string department
        string position
        boolean mfa_enabled
        datetime last_login
    }
    
    USER_PROFILE {
        int id PK
        int user_id FK
        string bio
        string location
        date birth_date
        string profile_picture
    }
    
    POLICY {
        int id PK
        string title
        text description
        text content
        string version
        string status
        int created_by_id FK
        int approved_by_id FK
        datetime created_at
        datetime updated_at
        datetime approved_at
        datetime published_at
    }
    
    POLICY_DOCUMENT {
        int id PK
        int policy_id FK
        string file
        string name
        datetime uploaded_at
    }
    
    POLICY_COMMENT {
        int id PK
        int policy_id FK
        int author_id FK
        text content
        datetime created_at
        datetime updated_at
    }
    
    RISK_CATEGORY {
        int id PK
        string name
        text description
    }
    
    RISK {
        int id PK
        string title
        text description
        int category_id FK
        int owner_id FK
        int identified_by_id FK
        int likelihood
        int impact
        decimal risk_score
        string priority
        text mitigation_plan
        int mitigation_owner_id FK
        string status
        datetime created_at
        datetime updated_at
        date due_date
    }
    
    RISK_MITIGATION {
        int id PK
        int risk_id FK
        string action
        text description
        int owner_id FK
        date due_date
        boolean completed
        date completion_date
        datetime created_at
    }
    
    RISK_REVIEW {
        int id PK
        int risk_id FK
        int reviewer_id FK
        text comments
        datetime review_date
    }
    
    COMPLIANCE_FRAMEWORK {
        int id PK
        string name
        text description
        string abbreviation
    }
    
    COMPLIANCE_REQUIREMENT {
        int id PK
        int framework_id FK
        string clause
        string title
        text description
    }
    
    COMPLIANCE_CHECKLIST {
        int id PK
        int requirement_id FK
        int assigned_to_id FK
        string status
        text notes
        datetime created_at
        datetime updated_at
        date due_date
    }
    
    COMPLIANCE_AUDIT {
        int id PK
        int framework_id FK
        int auditor_id FK
        date audit_date
        text findings
        text recommendations
        boolean completed
        datetime created_at
    }
```

## Table Descriptions

### Users

#### User
The main user table that extends Django's built-in User model.

**Fields:**
- `id` (AutoField): Primary key
- `password` (CharField): Hashed password
- `last_login` (DateTimeField): Last login timestamp
- `is_superuser` (BooleanField): Superuser status
- `username` (CharField): Unique username
- `first_name` (CharField): First name
- `last_name` (CharField): Last name
- `email` (EmailField): Email address
- `is_staff` (BooleanField): Staff status
- `is_active` (BooleanField): Active status
- `date_joined` (DateTimeField): Account creation date
- `role` (CharField): User role (ADMIN, MANAGER, EMPLOYEE, AUDITOR)
- `phone` (CharField): Phone number
- `department` (CharField): Department
- `position` (CharField): Position
- `mfa_enabled` (BooleanField): Multi-factor authentication status

#### UserProfile
Extended profile information for users.

**Fields:**
- `id` (AutoField): Primary key
- `user_id` (ForeignKey): Reference to User
- `bio` (TextField): Biography
- `location` (CharField): Location
- `birth_date` (DateField): Birth date
- `profile_picture` (ImageField): Profile picture

### Governance

#### Policy
Policies created and managed in the system.

**Fields:**
- `id` (AutoField): Primary key
- `title` (CharField): Policy title
- `description` (TextField): Policy description
- `content` (TextField): Policy content
- `version` (CharField): Policy version
- `status` (CharField): Policy status (DRAFT, REVIEW, APPROVED, PUBLISHED, ARCHIVED)
- `created_by_id` (ForeignKey): User who created the policy
- `approved_by_id` (ForeignKey): User who approved the policy
- `created_at` (DateTimeField): Creation timestamp
- `updated_at` (DateTimeField): Last update timestamp
- `approved_at` (DateTimeField): Approval timestamp
- `published_at` (DateTimeField): Publication timestamp

#### PolicyDocument
Supporting documents for policies.

**Fields:**
- `id` (AutoField): Primary key
- `policy_id` (ForeignKey): Reference to Policy
- `file` (FileField): Document file
- `name` (CharField): Document name
- `uploaded_at` (DateTimeField): Upload timestamp

#### PolicyComment
Comments on policies.

**Fields:**
- `id` (AutoField): Primary key
- `policy_id` (ForeignKey): Reference to Policy
- `author_id` (ForeignKey): User who made the comment
- `content` (TextField): Comment content
- `created_at` (DateTimeField): Creation timestamp
- `updated_at` (DateTimeField): Last update timestamp

### Risk Management

#### RiskCategory
Categories for different types of risks.

**Fields:**
- `id` (AutoField): Primary key
- `name` (CharField): Category name
- `description` (TextField): Category description

#### Risk
Risks identified and managed in the system.

**Fields:**
- `id` (AutoField): Primary key
- `title` (CharField): Risk title
- `description` (TextField): Risk description
- `category_id` (ForeignKey): Reference to RiskCategory
- `owner_id` (ForeignKey): User who owns the risk
- `identified_by_id` (ForeignKey): User who identified the risk
- `likelihood` (IntegerField): Likelihood score (1-5)
- `impact` (IntegerField): Impact score (1-5)
- `risk_score` (DecimalField): Calculated risk score
- `priority` (CharField): Risk priority (LOW, MEDIUM, HIGH, CRITICAL)
- `mitigation_plan` (TextField): Mitigation plan
- `mitigation_owner_id` (ForeignKey): User responsible for mitigation
- `status` (CharField): Risk status (IDENTIFIED, ASSESSED, MITIGATING, MONITORING, CLOSED)
- `created_at` (DateTimeField): Creation timestamp
- `updated_at` (DateTimeField): Last update timestamp
- `due_date` (DateField): Due date for risk resolution

#### RiskMitigation
Specific mitigation actions for risks.

**Fields:**
- `id` (AutoField): Primary key
- `risk_id` (ForeignKey): Reference to Risk
- `action` (CharField): Mitigation action
- `description` (TextField): Action description
- `owner_id` (ForeignKey): User responsible for the action
- `due_date` (DateField): Due date for the action
- `completed` (BooleanField): Completion status
- `completion_date` (DateField): Completion date
- `created_at` (DateTimeField): Creation timestamp

#### RiskReview
Periodic reviews of risks.

**Fields:**
- `id` (AutoField): Primary key
- `risk_id` (ForeignKey): Reference to Risk
- `reviewer_id` (ForeignKey): User who conducted the review
- `comments` (TextField): Review comments
- `review_date` (DateTimeField): Review timestamp

### Compliance

#### ComplianceFramework
Compliance frameworks like ISO, GDPR, etc.

**Fields:**
- `id` (AutoField): Primary key
- `name` (CharField): Framework name
- `description` (TextField): Framework description
- `abbreviation` (CharField): Framework abbreviation

#### ComplianceRequirement
Individual requirements within a compliance framework.

**Fields:**
- `id` (AutoField): Primary key
- `framework_id` (ForeignKey): Reference to ComplianceFramework
- `clause` (CharField): Requirement clause
- `title` (CharField): Requirement title
- `description` (TextField): Requirement description

#### ComplianceChecklist
Checklist for tracking compliance requirements.

**Fields:**
- `id` (AutoField): Primary key
- `requirement_id` (ForeignKey): Reference to ComplianceRequirement
- `assigned_to_id` (ForeignKey): User assigned to the checklist item
- `status` (CharField): Checklist status (TODO, IN_PROGRESS, COMPLETED, NOT_APPLICABLE)
- `notes` (TextField): Additional notes
- `created_at` (DateTimeField): Creation timestamp
- `updated_at` (DateTimeField): Last update timestamp
- `due_date` (DateField): Due date

#### ComplianceAudit
Audit records for compliance checks.

**Fields:**
- `id` (AutoField): Primary key
- `framework_id` (ForeignKey): Reference to ComplianceFramework
- `auditor_id` (ForeignKey): User who conducted the audit
- `audit_date` (DateField): Audit date
- `findings` (TextField): Audit findings
- `recommendations` (TextField): Audit recommendations
- `completed` (BooleanField): Completion status
- `created_at` (DateTimeField): Creation timestamp

## Indexes

The following indexes are recommended for optimal query performance:

1. **User table:**
   - `username` (unique)
   - `email`

2. **Policy table:**
   - `status`
   - `created_at`
   - `created_by_id`

3. **Risk table:**
   - `status`
   - `priority`
   - `category_id`
   - `created_at`

4. **ComplianceChecklist table:**
   - `status`
   - `assigned_to_id`
   - `requirement_id`

5. **ComplianceFramework table:**
   - `abbreviation` (unique)

## Constraints

1. **Foreign Key Constraints:**
   - All foreign key relationships are enforced by the database

2. **Unique Constraints:**
   - `User.username` is unique
   - `ComplianceFramework.abbreviation` is unique

3. **Check Constraints:**
   - `Risk.likelihood` between 1 and 5
   - `Risk.impact` between 1 and 5

## Notes

1. The schema uses Django's default naming conventions for foreign key fields (e.g., `user_id` for a ForeignKey to User).

2. All timestamp fields use Django's timezone-aware datetime fields.

3. File fields (e.g., `PolicyDocument.file`, `UserProfile.profile_picture`) store file paths relative to the media root.

4. The schema is designed to be extensible, allowing for additional fields to be added as requirements evolve.