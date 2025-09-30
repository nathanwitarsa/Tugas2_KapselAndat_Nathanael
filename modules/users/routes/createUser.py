from fastapi import APIRouter, HTTPException
from modules.users.schema.userSchema import UserCreate, UserResponse
from datetime import datetime

router = APIRouter()

# Simulasi database sederhana (sementara list di memory)
fake_users_db = []
user_id_counter = 1

@router.post("/", response_model=UserResponse, status_code=201)
def create_user(user: UserCreate):
    global user_id_counter

    # cek apakah username sudah ada
    if any(u["username"] == user.username for u in fake_users_db):
        raise HTTPException(status_code=400, detail="Username already exists")

    new_user = {
        "id": user_id_counter,
        "username": user.username,
        "email": user.email,
        "password": user.password,  # production: harus di-hash
        "role": user.role,
        "created_at": datetime.now(),
        "updated_at": datetime.now()
    }

    fake_users_db.append(new_user)
    user_id_counter += 1
    return new_user
