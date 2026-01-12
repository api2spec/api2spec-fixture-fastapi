# api2spec-fixture-fastapi

A FastAPI fixture for testing api2spec.

## Setup

Install dependencies:

```bash
pip install -e .
```

Or with poetry:

```bash
poetry install
```

## Running

Start the server:

```bash
uvicorn main:app --port 8080
```

Or with auto-reload for development:

```bash
uvicorn main:app --port 8080 --reload
```

Or run directly:

```bash
python main.py
```

## Endpoints

- `GET /health` - Health check
- `GET /health/ready` - Readiness check
- `GET /users` - List all users
- `GET /users/{user_id}` - Get a user by ID
- `POST /users` - Create a new user
- `PUT /users/{user_id}` - Update a user
- `DELETE /users/{user_id}` - Delete a user
- `GET /users/{user_id}/posts` - Get posts by user
- `GET /posts` - List all posts (supports `limit` and `offset` query params)
- `GET /posts/{post_id}` - Get a post by ID
- `POST /posts` - Create a new post
