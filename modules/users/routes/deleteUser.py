from fastapi import APIRouter, HTTPException, Query
from modules.users.routes.createUser import fake_users_db

router = APIRouter()

@router.delete("/{user_id}", status_code=204)
def delete_user(user_id: int, role: str = Query(...)):
    if role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can delete users")

    for i, user in enumerate(fake_users_db):
        if user["id"] == user_id:
            fake_users_db.pop(i)
            return

    raise HTTPException(status_code=404, detail="User not found")
