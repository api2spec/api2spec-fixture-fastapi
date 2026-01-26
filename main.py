from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()


class HealthStatus(BaseModel):
    status: str
    version: str


class User(BaseModel):
    id: int | None = None
    name: str
    email: str


class Post(BaseModel):
    id: int | None = None
    user_id: int
    title: str
    body: str


# Sample data
users_db = [
    {"id": 1, "name": "Alice", "email": "alice@example.com"},
    {"id": 2, "name": "Bob", "email": "bob@example.com"},
]

posts_db = [
    {"id": 1, "user_id": 1, "title": "First Post", "body": "Hello world"},
    {"id": 2, "user_id": 1, "title": "Second Post", "body": "Another post"},
]


@app.get("/health")
def health() -> HealthStatus:
    return HealthStatus(status="ok", version="0.1.0")


@app.get("/health/ready")
def ready() -> HealthStatus:
    return HealthStatus(status="ready", version="0.1.0")


@app.get("/users")
def list_users() -> list[User]:
    return [User(**u) for u in users_db]


@app.get("/users/{user_id}")
def get_user(user_id: int) -> User:
    if user_id > 100:
        raise HTTPException(status_code=404, detail="User not found")
    return User(id=user_id, name="Sample User", email="user@example.com")


@app.post("/users", status_code=status.HTTP_201_CREATED)
def create_user(user: User) -> User:
    user.id = 1
    return user


@app.put("/users/{user_id}")
def update_user(user_id: int, user: User) -> User:
    if user_id > 100:
        raise HTTPException(status_code=404, detail="User not found")
    user.id = user_id
    return user


@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int) -> None:
    if user_id > 100:
        raise HTTPException(status_code=404, detail="User not found")


@app.get("/users/{user_id}/posts")
def get_user_posts(user_id: int) -> list[Post]:
    if user_id > 100:
        raise HTTPException(status_code=404, detail="User not found")
    return [Post(id=1, user_id=user_id, title="User Post", body="Content")]


@app.get("/posts")
def list_posts(limit: int | None = None, offset: int | None = None) -> list[Post]:
    return [Post(**p) for p in posts_db]


@app.get("/posts/{post_id}")
def get_post(post_id: int) -> Post:
    if post_id > 100:
        raise HTTPException(status_code=404, detail="Post not found")
    return Post(id=post_id, user_id=1, title="Sample Post", body="Post body")


@app.post("/posts", status_code=status.HTTP_201_CREATED)
def create_post(post: Post) -> Post:
    post.id = 1
    return post


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
