import pytest
from httpx import AsyncClient

# Global variables to store data between tests (simple way for sequential tests)
user_data = {"email": "test@example.com", "username": "testuser", "password": "password123"}
user2_data = {"email": "test2@example.com", "username": "testuser2", "password": "password123"}
post_id = None
comment_id = None
token = None
token2 = None

@pytest.mark.asyncio
async def test_full_flow(async_client: AsyncClient):
    # Register User 1
    response = await async_client.post("/api/v1/auth/register", json=user_data)
    if response.status_code == 400:
        assert response.json()["detail"] == "The user with this username already exists in the system."
    else:
        assert response.status_code == 200
        data = response.json()
        assert data["email"] == user_data["email"]

    # Register User 2
    response = await async_client.post("/api/v1/auth/register", json=user2_data)
    if response.status_code != 400:
        assert response.status_code == 200

    # Login User 1
    response = await async_client.post("/api/v1/auth/login", json={"email": user_data["email"], "password": user_data["password"]})
    assert response.status_code == 200
    token = response.json()["access_token"]
    
    # Login User 2
    response = await async_client.post("/api/v1/auth/login", json={"email": user2_data["email"], "password": user2_data["password"]})
    assert response.status_code == 200
    token2 = response.json()["access_token"]

    # Create Post by User 1
    headers = {"Authorization": f"Bearer {token}"}
    response = await async_client.post("/api/v1/posts/", json={"title": "Test Post", "content": "Content"}, headers=headers)
    assert response.status_code == 200
    data = response.json()
    post_id = data["id"]
    assert data["title"] == "Test Post"

    # User 2 comments on User 1's post
    headers2 = {"Authorization": f"Bearer {token2}"}
    response = await async_client.post(f"/api/v1/posts/{post_id}/comments", json={"content": "Nice post!"}, headers=headers2)
    assert response.status_code == 200
    data = response.json()
    comment_id = data["id"]
    assert data["content"] == "Nice post!"

    # User 1 (Post Owner) deletes User 2's comment -> Should succeed
    response = await async_client.delete(f"/api/v1/comments/{comment_id}", headers=headers)
    assert response.status_code == 200
    
    # User 2 creates another comment
    response = await async_client.post(f"/api/v1/posts/{post_id}/comments", json={"content": "Another comment"}, headers=headers2)
    comment_id_2 = response.json()["id"]
    
    # User 2 (Comment Owner) deletes their own comment -> Should succeed
    response = await async_client.delete(f"/api/v1/comments/{comment_id_2}", headers=headers2)
    assert response.status_code == 200

    # User 1 creates a comment
    response = await async_client.post(f"/api/v1/posts/{post_id}/comments", json={"content": "My comment"}, headers=headers)
    my_comment_id = response.json()["id"]
    
    # User 2 tries to delete User 1's comment -> Should fail
    response = await async_client.delete(f"/api/v1/comments/{my_comment_id}", headers=headers2)
    assert response.status_code == 400
    assert response.json()["detail"] == "Not enough permissions"
