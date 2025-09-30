from typing import Union
from fastapi import FastAPI
from modules.users.routes import createUser, readUser, updateUser, deleteUser

app = FastAPI()
# include routers untuk Users
app.include_router(createUser.router, prefix="/users", tags=["users"])
app.include_router(readUser.router, prefix="/users", tags=["users"])
app.include_router(updateUser.router, prefix="/users", tags=["users"])
app.include_router(deleteUser.router, prefix="/users", tags=["users"])

@app.get("/")
def read_root():
    return {"message": "Users API is running 🚀"}