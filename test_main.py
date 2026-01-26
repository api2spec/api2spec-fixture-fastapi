"""Integration tests for FastAPI fixture application."""

import pytest
from fastapi.testclient import TestClient

from main import app


@pytest.fixture
def client() -> TestClient:
    """Create a test client for the FastAPI application."""
    return TestClient(app)


class TestHealthEndpoints:
    """Tests for health check endpoints."""

    def test_health_returns_ok_status(self, client: TestClient) -> None:
        """GET /health should return status ok."""
        response = client.get("/health")

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert data["version"] == "0.1.0"

    def test_health_ready_returns_ready_status(self, client: TestClient) -> None:
        """GET /health/ready should return status ready."""
        response = client.get("/health/ready")

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ready"
        assert data["version"] == "0.1.0"


class TestUsersEndpoints:
    """Tests for user CRUD endpoints."""

    def test_list_users_returns_users(self, client: TestClient) -> None:
        """GET /users should return a list of users."""
        response = client.get("/users")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 2
        assert data[0]["name"] == "Alice"
        assert data[1]["name"] == "Bob"

    def test_get_user_returns_user(self, client: TestClient) -> None:
        """GET /users/{user_id} should return a user."""
        response = client.get("/users/1")

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == 1
        assert data["name"] == "Sample User"
        assert data["email"] == "user@example.com"

    def test_get_user_with_invalid_id_returns_422(self, client: TestClient) -> None:
        """GET /users/{user_id} with non-integer ID should return 422."""
        response = client.get("/users/invalid")

        assert response.status_code == 422

    def test_create_user_returns_201(self, client: TestClient) -> None:
        """POST /users should create a user and return 201."""
        user_data = {"name": "Charlie", "email": "charlie@example.com"}
        response = client.post("/users", json=user_data)

        assert response.status_code == 201
        data = response.json()
        assert data["id"] == 1
        assert data["name"] == "Charlie"
        assert data["email"] == "charlie@example.com"

    def test_create_user_missing_name_returns_422(self, client: TestClient) -> None:
        """POST /users with missing name should return 422."""
        user_data = {"email": "test@example.com"}
        response = client.post("/users", json=user_data)

        assert response.status_code == 422

    def test_create_user_missing_email_returns_422(self, client: TestClient) -> None:
        """POST /users with missing email should return 422."""
        user_data = {"name": "Test User"}
        response = client.post("/users", json=user_data)

        assert response.status_code == 422

    def test_create_user_empty_body_returns_422(self, client: TestClient) -> None:
        """POST /users with empty body should return 422."""
        response = client.post("/users", json={})

        assert response.status_code == 422

    def test_update_user_returns_updated_user(self, client: TestClient) -> None:
        """PUT /users/{user_id} should update and return the user."""
        user_data = {"name": "Updated Name", "email": "updated@example.com"}
        response = client.put("/users/1", json=user_data)

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == 1
        assert data["name"] == "Updated Name"
        assert data["email"] == "updated@example.com"

    def test_update_user_missing_fields_returns_422(self, client: TestClient) -> None:
        """PUT /users/{user_id} with missing fields should return 422."""
        response = client.put("/users/1", json={"name": "Only Name"})

        assert response.status_code == 422

    def test_update_user_invalid_id_returns_422(self, client: TestClient) -> None:
        """PUT /users/{user_id} with invalid ID should return 422."""
        user_data = {"name": "Test", "email": "test@example.com"}
        response = client.put("/users/invalid", json=user_data)

        assert response.status_code == 422

    def test_delete_user_returns_204(self, client: TestClient) -> None:
        """DELETE /users/{user_id} should return 204 No Content."""
        response = client.delete("/users/1")

        assert response.status_code == 204
        assert response.content == b""

    def test_delete_user_invalid_id_returns_422(self, client: TestClient) -> None:
        """DELETE /users/{user_id} with invalid ID should return 422."""
        response = client.delete("/users/invalid")

        assert response.status_code == 422

    def test_get_user_posts_returns_posts(self, client: TestClient) -> None:
        """GET /users/{user_id}/posts should return user's posts."""
        response = client.get("/users/1/posts")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 1
        assert data[0]["user_id"] == 1
        assert data[0]["title"] == "User Post"

    def test_get_user_posts_invalid_id_returns_422(self, client: TestClient) -> None:
        """GET /users/{user_id}/posts with invalid ID should return 422."""
        response = client.get("/users/invalid/posts")

        assert response.status_code == 422

    def test_get_user_not_found_returns_404(self, client: TestClient) -> None:
        """GET /users/{user_id} with ID > 100 should return 404."""
        response = client.get("/users/101")

        assert response.status_code == 404
        data = response.json()
        assert data["detail"] == "User not found"

    def test_update_user_not_found_returns_404(self, client: TestClient) -> None:
        """PUT /users/{user_id} with ID > 100 should return 404."""
        user_data = {"name": "Test", "email": "test@example.com"}
        response = client.put("/users/101", json=user_data)

        assert response.status_code == 404
        data = response.json()
        assert data["detail"] == "User not found"

    def test_delete_user_not_found_returns_404(self, client: TestClient) -> None:
        """DELETE /users/{user_id} with ID > 100 should return 404."""
        response = client.delete("/users/101")

        assert response.status_code == 404
        data = response.json()
        assert data["detail"] == "User not found"

    def test_get_user_posts_not_found_returns_404(self, client: TestClient) -> None:
        """GET /users/{user_id}/posts with ID > 100 should return 404."""
        response = client.get("/users/101/posts")

        assert response.status_code == 404
        data = response.json()
        assert data["detail"] == "User not found"


class TestPostsEndpoints:
    """Tests for post CRUD endpoints."""

    def test_list_posts_returns_posts(self, client: TestClient) -> None:
        """GET /posts should return a list of posts."""
        response = client.get("/posts")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 2
        assert data[0]["title"] == "First Post"
        assert data[1]["title"] == "Second Post"

    def test_list_posts_with_limit_query_param(self, client: TestClient) -> None:
        """GET /posts with limit parameter should be accepted."""
        response = client.get("/posts", params={"limit": 10})

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)

    def test_list_posts_with_offset_query_param(self, client: TestClient) -> None:
        """GET /posts with offset parameter should be accepted."""
        response = client.get("/posts", params={"offset": 5})

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)

    def test_list_posts_with_pagination_params(self, client: TestClient) -> None:
        """GET /posts with both limit and offset should be accepted."""
        response = client.get("/posts", params={"limit": 10, "offset": 0})

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)

    def test_list_posts_invalid_limit_type_returns_422(
        self, client: TestClient
    ) -> None:
        """GET /posts with non-integer limit should return 422."""
        response = client.get("/posts", params={"limit": "invalid"})

        assert response.status_code == 422

    def test_get_post_returns_post(self, client: TestClient) -> None:
        """GET /posts/{post_id} should return a post."""
        response = client.get("/posts/1")

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == 1
        assert data["user_id"] == 1
        assert data["title"] == "Sample Post"
        assert data["body"] == "Post body"

    def test_get_post_invalid_id_returns_422(self, client: TestClient) -> None:
        """GET /posts/{post_id} with non-integer ID should return 422."""
        response = client.get("/posts/invalid")

        assert response.status_code == 422

    def test_get_post_not_found_returns_404(self, client: TestClient) -> None:
        """GET /posts/{post_id} with ID > 100 should return 404."""
        response = client.get("/posts/101")

        assert response.status_code == 404
        data = response.json()
        assert data["detail"] == "Post not found"

    def test_create_post_returns_201(self, client: TestClient) -> None:
        """POST /posts should create a post and return 201."""
        post_data = {"user_id": 1, "title": "New Post", "body": "Post content"}
        response = client.post("/posts", json=post_data)

        assert response.status_code == 201
        data = response.json()
        assert data["id"] == 1
        assert data["user_id"] == 1
        assert data["title"] == "New Post"
        assert data["body"] == "Post content"

    def test_create_post_missing_user_id_returns_422(
        self, client: TestClient
    ) -> None:
        """POST /posts with missing user_id should return 422."""
        post_data = {"title": "New Post", "body": "Post content"}
        response = client.post("/posts", json=post_data)

        assert response.status_code == 422

    def test_create_post_missing_title_returns_422(self, client: TestClient) -> None:
        """POST /posts with missing title should return 422."""
        post_data = {"user_id": 1, "body": "Post content"}
        response = client.post("/posts", json=post_data)

        assert response.status_code == 422

    def test_create_post_missing_body_returns_422(self, client: TestClient) -> None:
        """POST /posts with missing body should return 422."""
        post_data = {"user_id": 1, "title": "New Post"}
        response = client.post("/posts", json=post_data)

        assert response.status_code == 422

    def test_create_post_empty_body_returns_422(self, client: TestClient) -> None:
        """POST /posts with empty request body should return 422."""
        response = client.post("/posts", json={})

        assert response.status_code == 422

    def test_create_post_invalid_user_id_type_returns_422(
        self, client: TestClient
    ) -> None:
        """POST /posts with non-integer user_id should return 422."""
        post_data = {"user_id": "invalid", "title": "New Post", "body": "Content"}
        response = client.post("/posts", json=post_data)

        assert response.status_code == 422


class TestNotFoundEndpoints:
    """Tests for non-existent endpoints."""

    def test_unknown_endpoint_returns_404(self, client: TestClient) -> None:
        """GET to non-existent endpoint should return 404."""
        response = client.get("/nonexistent")

        assert response.status_code == 404

    def test_wrong_method_returns_405(self, client: TestClient) -> None:
        """PATCH to endpoint that doesn't support it should return 405."""
        response = client.patch("/users/1", json={"name": "Test"})

        assert response.status_code == 405
