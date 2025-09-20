# CompliEdge API Endpoints

## Authentication

### User Registration
- **URL**: `/api/users/register/`
- **Method**: `POST`
- **Description**: Register a new user
- **Request Body**:
  ```json
  {
    "username": "string",
    "email": "string",
    "password": "string",
    "first_name": "string",
    "last_name": "string"
  }
  ```
- **Response**:
  ```json
  {
    "id": "integer",
    "username": "string",
    "email": "string",
    "first_name": "string",
    "last_name": "string",
    "role": "string"
  }
  ```

### User Login
- **URL**: `/api/users/login/`
- **Method**: `POST`
- **Description**: Authenticate a user
- **Request Body**:
  ```json
  {
    "username": "string",
    "password": "string"
  }
  ```
- **Response**:
  ```json
  {
    "token": "string",
    "user": {
      "id": "integer",
      "username": "string",
      "email": "string",
      "first_name": "string",
      "last_name": "string",
      "role": "string"
    }
  }
  ```

### User Profile
- **URL**: `/api/users/profile/`
- **Method**: `GET`, `PUT`, `PATCH`
- **Description**: Get or update user profile
- **Headers**: `Authorization: Token <token>`
- **Response**:
  ```json
  {
    "id": "integer",
    "username": "string",
    "email": "string",
    "first_name": "string",
    "last_name": "string",
    "role": "string",
    "profile": {
      "bio": "string",
      "location": "string",
      "birth_date": "date",
      "profile_picture": "string"
    }
  }
  ```

## Governance

### Policies

#### List Policies
- **URL**: `/api/governance/policies/`
- **Method**: `GET`
- **Description**: Get a list of policies
- **Query Parameters**:
  - `status`: Filter by policy status
  - `search`: Search by title or description
  - `page`: Page number for pagination
- **Headers**: `Authorization: Token <token>`
- **Response**:
  ```json
  {
    "count": "integer",
    "next": "string",
    "previous": "string",
    "results": [
      {
        "id": "integer",
        "title": "string",
        "description": "string",
        "version": "string",
        "status": "string",
        "created_at": "datetime",
        "updated_at": "datetime",
        "created_by": "object"
      }
    ]
  }
  ```

#### Create Policy
- **URL**: `/api/governance/policies/`
- **Method**: `POST`
- **Description**: Create a new policy
- **Headers**: `Authorization: Token <token>`
- **Request Body**:
  ```json
  {
    "title": "string",
    "description": "string",
    "content": "string",
    "version": "string",
    "status": "string"
  }
  ```
- **Response**:
  ```json
  {
    "id": "integer",
    "title": "string",
    "description": "string",
    "content": "string",
    "version": "string",
    "status": "string",
    "created_at": "datetime",
    "updated_at": "datetime",
    "created_by": "object"
  }
  ```

#### Get Policy Detail
- **URL**: `/api/governance/policies/{id}/`
- **Method**: `GET`
- **Description**: Get details of a specific policy
- **Headers**: `Authorization: Token <token>`
- **Response**:
  ```json
  {
    "id": "integer",
    "title": "string",
    "description": "string",
    "content": "string",
    "version": "string",
    "status": "string",
    "created_at": "datetime",
    "updated_at": "datetime",
    "approved_at": "datetime",
    "published_at": "datetime",
    "created_by": "object",
    "approved_by": "object",
    "documents": [
      {
        "id": "integer",
        "name": "string",
        "file": "string",
        "uploaded_at": "datetime"
      }
    ],
    "comments": [
      {
        "id": "integer",
        "content": "string",
        "author": "object",
        "created_at": "datetime"
      }
    ]
  }
  ```

#### Update Policy
- **URL**: `/api/governance/policies/{id}/`
- **Method**: `PUT`, `PATCH`
- **Description**: Update a policy
- **Headers**: `Authorization: Token <token>`
- **Request Body**:
  ```json
  {
    "title": "string",
    "description": "string",
    "content": "string",
    "version": "string",
    "status": "string"
  }
  ```
- **Response**:
  ```json
  {
    "id": "integer",
    "title": "string",
    "description": "string",
    "content": "string",
    "version": "string",
    "status": "string",
    "created_at": "datetime",
    "updated_at": "datetime",
    "created_by": "object"
  }
  ```

#### Delete Policy
- **URL**: `/api/governance/policies/{id}/`
- **Method**: `DELETE`
- **Description**: Delete a policy
- **Headers**: `Authorization: Token <token>`
- **Response**: `204 No Content`

## Risk Management

### Risks

#### List Risks
- **URL**: `/api/risk/risks/`
- **Method**: `GET`
- **Description**: Get a list of risks
- **Query Parameters**:
  - `status`: Filter by risk status
  - `priority`: Filter by risk priority
  - `category`: Filter by risk category
  - `search`: Search by title or description
  - `page`: Page number for pagination
- **Headers**: `Authorization: Token <token>`
- **Response**:
  ```json
  {
    "count": "integer",
    "next": "string",
    "previous": "string",
    "results": [
      {
        "id": "integer",
        "title": "string",
        "description": "string",
        "likelihood": "integer",
        "impact": "integer",
        "risk_score": "number",
        "priority": "string",
        "status": "string",
        "created_at": "datetime",
        "category": "object",
        "owner": "object"
      }
    ]
  }
  ```

#### Create Risk
- **URL**: `/api/risk/risks/`
- **Method**: `POST`
- **Description**: Create a new risk
- **Headers**: `Authorization: Token <token>`
- **Request Body**:
  ```json
  {
    "title": "string",
    "description": "string",
    "category": "integer",
    "likelihood": "integer",
    "impact": "integer",
    "mitigation_plan": "string",
    "due_date": "date"
  }
  ```
- **Response**:
  ```json
  {
    "id": "integer",
    "title": "string",
    "description": "string",
    "likelihood": "integer",
    "impact": "integer",
    "risk_score": "number",
    "priority": "string",
    "status": "string",
    "created_at": "datetime",
    "category": "object",
    "owner": "object",
    "identified_by": "object"
  }
  ```

#### Get Risk Detail
- **URL**: `/api/risk/risks/{id}/`
- **Method**: `GET`
- **Description**: Get details of a specific risk
- **Headers**: `Authorization: Token <token>`
- **Response**:
  ```json
  {
    "id": "integer",
    "title": "string",
    "description": "string",
    "likelihood": "integer",
    "impact": "integer",
    "risk_score": "number",
    "priority": "string",
    "status": "string",
    "created_at": "datetime",
    "updated_at": "datetime",
    "due_date": "date",
    "category": "object",
    "owner": "object",
    "identified_by": "object",
    "mitigation_owner": "object",
    "mitigation_plan": "string",
    "mitigations": [
      {
        "id": "integer",
        "action": "string",
        "description": "string",
        "owner": "object",
        "due_date": "date",
        "completed": "boolean",
        "completion_date": "date",
        "created_at": "datetime"
      }
    ],
    "reviews": [
      {
        "id": "integer",
        "reviewer": "object",
        "comments": "string",
        "review_date": "datetime"
      }
    ]
  }
  ```

#### Update Risk
- **URL**: `/api/risk/risks/{id}/`
- **Method**: `PUT`, `PATCH`
- **Description**: Update a risk
- **Headers**: `Authorization: Token <token>`
- **Request Body**:
  ```json
  {
    "title": "string",
    "description": "string",
    "category": "integer",
    "likelihood": "integer",
    "impact": "integer",
    "status": "string",
    "mitigation_plan": "string",
    "due_date": "date"
  }
  ```
- **Response**:
  ```json
  {
    "id": "integer",
    "title": "string",
    "description": "string",
    "likelihood": "integer",
    "impact": "integer",
    "risk_score": "number",
    "priority": "string",
    "status": "string",
    "created_at": "datetime",
    "updated_at": "datetime",
    "category": "object",
    "owner": "object"
  }
  ```

#### Delete Risk
- **URL**: `/api/risk/risks/{id}/`
- **Method**: `DELETE`
- **Description**: Delete a risk
- **Headers**: `Authorization: Token <token>`
- **Response**: `204 No Content`

## Compliance

### Frameworks

#### List Frameworks
- **URL**: `/api/compliance/frameworks/`
- **Method**: `GET`
- **Description**: Get a list of compliance frameworks
- **Query Parameters**:
  - `search`: Search by name or abbreviation
  - `page`: Page number for pagination
- **Headers**: `Authorization: Token <token>`
- **Response**:
  ```json
  {
    "count": "integer",
    "next": "string",
    "previous": "string",
    "results": [
      {
        "id": "integer",
        "name": "string",
        "description": "string",
        "abbreviation": "string"
      }
    ]
  }
  ```

### Requirements

#### List Requirements
- **URL**: `/api/compliance/requirements/`
- **Method**: `GET`
- **Description**: Get a list of compliance requirements
- **Query Parameters**:
  - `framework`: Filter by framework ID
  - `search`: Search by clause or title
  - `page`: Page number for pagination
- **Headers**: `Authorization: Token <token>`
- **Response**:
  ```json
  {
    "count": "integer",
    "next": "string",
    "previous": "string",
    "results": [
      {
        "id": "integer",
        "clause": "string",
        "title": "string",
        "description": "string",
        "framework": "object"
      }
    ]
  }
  ```

### Checklists

#### List Checklists
- **URL**: `/api/compliance/checklists/`
- **Method**: `GET`
- **Description**: Get a list of compliance checklists
- **Query Parameters**:
  - `framework`: Filter by framework ID
  - `status`: Filter by checklist status
  - `assigned_to`: Filter by assigned user ID
  - `page`: Page number for pagination
- **Headers**: `Authorization: Token <token>`
- **Response**:
  ```json
  {
    "count": "integer",
    "next": "string",
    "previous": "string",
    "results": [
      {
        "id": "integer",
        "requirement": "object",
        "assigned_to": "object",
        "status": "string",
        "notes": "string",
        "created_at": "datetime",
        "updated_at": "datetime",
        "due_date": "date"
      }
    ]
  }
  ```

#### Update Checklist
- **URL**: `/api/compliance/checklists/{id}/`
- **Method**: `PUT`, `PATCH`
- **Description**: Update a compliance checklist
- **Headers**: `Authorization: Token <token>`
- **Request Body**:
  ```json
  {
    "status": "string",
    "notes": "string",
    "due_date": "date"
  }
  ```
- **Response**:
  ```json
  {
    "id": "integer",
    "requirement": "object",
    "assigned_to": "object",
    "status": "string",
    "notes": "string",
    "created_at": "datetime",
    "updated_at": "datetime",
    "due_date": "date"
  }
  ```

## Dashboard

### Analytics

#### Get Dashboard Data
- **URL**: `/api/dashboard/analytics/`
- **Method**: `GET`
- **Description**: Get dashboard analytics data
- **Headers**: `Authorization: Token <token>`
- **Response**:
  ```json
  {
    "total_users": "integer",
    "users_by_role": [
      {
        "role": "string",
        "count": "integer"
      }
    ],
    "total_policies": "integer",
    "policies_by_status": [
      {
        "status": "string",
        "count": "integer"
      }
    ],
    "total_risks": "integer",
    "risks_by_priority": [
      {
        "priority": "string",
        "count": "integer"
      }
    ],
    "risks_by_status": [
      {
        "status": "string",
        "count": "integer"
      }
    ],
    "total_checklists": "integer",
    "checklists_by_status": [
      {
        "status": "string",
        "count": "integer"
      }
    ],
    "total_audits": "integer"
  }
  ```

## Error Responses

All API endpoints return appropriate HTTP status codes:

- `200 OK`: Successful GET, PUT, PATCH requests
- `201 Created`: Successful POST requests
- `204 No Content`: Successful DELETE requests
- `400 Bad Request`: Invalid request data
- `401 Unauthorized`: Authentication required
- `403 Forbidden`: Insufficient permissions
- `404 Not Found`: Resource not found
- `500 Internal Server Error`: Server error

Error responses follow this format:
```json
{
  "detail": "Error message"
}
```