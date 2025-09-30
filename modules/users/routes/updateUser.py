from fastapi import APIRouter, HTTPException, Query, Body
from modules.users.routes.createUser import fake_users_db
from modules.users.schema.userSchema import UserUpdate, UserResponse
from datetime import datetime

router = APIRouter()

@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    role: str = Query(...),             # role dicek duluan
    data: UserUpdate = Body(None)       # body opsional
):
    # --- role check dulu ---
    if role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can update users")

    # --- cek body kosong ---
    if data is None:
        raise HTTPException(status_code=400, detail="No data provided")

    # --- cari user ---
    for user in fake_users_db:
        if user["id"] == user_id:
            if data.username is not None:
                user["username"] = data.username
            if data.email is not None:
                user["email"] = data.email
            if data.password is not None:
                user["password"] = data.password  # ⚠️ seharusnya di-hash kalau real app
            if data.role is not None:
                user["role"] = data.role

            user["updated_at"] = datetime.now()
            return user

    raise HTTPException(status_code=404, detail="User not found")
