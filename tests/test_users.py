import pytest
from fastapi.testclient import TestClient
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import app

client = TestClient(app)

# --- CREATE ---
def test_create_user_success():
    response = client.post("/users/", json={
        "username": "johndoe",
        "email": "john@example.com",
        "password": "Password1!",
        "role": "staff"
    })
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "johndoe"
    assert data["email"] == "john@example.com"
    assert data["role"] == "staff"
    assert "id" in data

def test_create_user_invalid_password():
    response = client.post("/users/", json={
        "username": "janedoe",
        "email": "jane@example.com",
        "password": "password",   # tidak ada huruf besar, angka, karakter khusus
        "role": "staff"
    })
    assert response.status_code == 422  # unprocessable entity (validasi gagal)

# --- READ ---
def test_read_all_users_as_admin():
    response = client.get("/users/?role=admin")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_read_all_users_as_staff_forbidden():
    response = client.get("/users/?role=staff")
    assert response.status_code == 403

# --- UPDATE ---
def test_update_user_as_admin():
    response = client.put("/users/1?role=admin", json={
        "username": "johnupdated"
    })
    assert response.status_code == 200
    assert response.json()["username"] == "johnupdated"

def test_update_user_as_staff_forbidden():
    response = client.put("/users/1?role=staff", json={
        "username": "shouldfail"
    })
    assert response.status_code == 403

# --- DELETE ---
def test_delete_user_as_admin():
    response = client.delete("/users/1?role=admin")
    assert response.status_code == 204

def test_delete_user_as_staff_forbidden():
    response = client.delete("/users/1?role=staff")
    assert response.status_code == 403
