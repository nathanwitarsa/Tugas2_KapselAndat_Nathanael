from fastapi import APIRouter, HTTPException, Query
from modules.users.routes.createUser import fake_users_db  # ambil dari createUser
from modules.users.schema.userSchema import UserResponse
from typing import List

router = APIRouter()

# GET All User hanya oleh admin
@router.get("/", response_model=List[UserResponse])
def read_all_users(role: str = Query(...)):
    if role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can read all users")
    return fake_users_db

# GET user by id
@router.get("/{user_id}", response_model=UserResponse)
def read_user(user_id: int, role: str = Query(...)):
    user = next((u for u in fake_users_db if u["id"] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # staff hanya boleh lihat datanya sendiri
    if role == "staff" and user["role"] != "staff":
        raise HTTPException(status_code=403, detail="Staff can only read their own data")

    return user
