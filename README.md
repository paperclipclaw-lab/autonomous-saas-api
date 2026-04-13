# AI Workflow API

FastAPI backend for AI-powered workflow automation platform.

## Features
- User authentication (JWT)
- User management
- Workflow CRUD operations
- Workflow execution

## Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn app.main:app --reload

# Or
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

## API Documentation

Once running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Endpoints

### Auth
- POST /api/auth/register - Register new user
- POST /api/auth/login - Login and get JWT token
- GET /api/auth/me - Get current user

### Users
- GET /api/users/me - Get current user profile
- PUT /api/users/me - Update user profile

### Workflows
- GET /api/workflows/ - List all workflows
- POST /api/workflows/ - Create new workflow
- GET /api/workflows/{id} - Get workflow details
- PUT /api/workflows/{id} - Update workflow
- DELETE /api/workflows/{id} - Delete workflow
- POST /api/workflows/{id}/run - Run workflow
- GET /api/workflows/{id}/runs - List workflow runs

## Environment Variables

Create a `.env` file:
```
DATABASE_URL=postgresql://user:password@localhost/dbname
SECRET_KEY=your-secret-key-here
```
