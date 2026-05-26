import sys
import os

# Добавляем корень проекта в PYTHONPATH
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

# Тестовые данные
users = [
    {"id": 1, "name": "Ivan Ivanov", "email": "i.i.ivanov@mail.com"},
    {"id": 2, "name": "Petr Petrov", "email": "p.p.petrov@mail.com"}
]

def test_get_existed_user():
    response = client.get("/api/v1/user", params={"email": users[0]["email"]})
    assert response.status_code == 200

def test_get_unexisted_user():
    response = client.get("/api/v1/user", params={"email": "non.existent@mail.com"})
    assert response.status_code == 404

def test_create_user_with_valid_email():
    response = client.post("/api/v1/user", json={
        "name": "New Test User",
        "email": "new.test.user@example.com"
    })
    assert response.status_code in [200, 201]

def test_create_user_with_invalid_email():
    response = client.post("/api/v1/user", json={
        "name": "Duplicate User",
        "email": users[0]["email"]
    })
    assert response.status_code in [400, 409]

def test_delete_user():
    response = client.delete("/api/v1/user", params={"email": users[1]["email"]})
    assert response.status_code in [200, 204]
