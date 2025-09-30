from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field, field_validator, ConfigDict
import re

# ----- Base schema -----
class UserBase(BaseModel):
    username: str = Field(
        ...,
        min_length=6,
        max_length=15,
        pattern="^[a-z0-9]+$",
        description="Hanya huruf kecil & angka, panjang 6–15 karakter"
    )
    email: EmailStr
    role: str = Field(..., pattern="^(admin|staff)$")

# ----- Schema untuk create user -----
class UserCreate(UserBase):
    password: str = Field(..., min_length=8, max_length=20)

    @field_validator("password")
    @classmethod
    def validate_password(cls, v: str):
        if not re.search(r"[a-z]", v):
            raise ValueError("Password must contain at least one lowercase letter")
        if not re.search(r"[A-Z]", v):
            raise ValueError("Password must contain at least one uppercase letter")
        if not re.search(r"[0-9]", v):
            raise ValueError("Password must contain at least one digit")
        if not re.search(r"[!@]", v):
            raise ValueError("Password must contain at least one special character (! or @)")
        if re.search(r"[^a-zA-Z0-9!@]", v):
            raise ValueError("Password can only contain letters, numbers, ! and @")
        return v

# ----- Schema untuk update user -----
class UserUpdate(BaseModel):
    username: Optional[str] = Field(
        None, min_length=6, max_length=15, pattern="^[a-z0-9]+$"
    )
    email: Optional[EmailStr] = None
    password: Optional[str] = Field(None, min_length=8, max_length=20)
    role: Optional[str] = Field(None, pattern="^(admin|staff)$")

    @field_validator("password")
    @classmethod
    def validate_password(cls, v: Optional[str]):
        if v is None:
            return v
        if not re.search(r"[a-z]", v):
            raise ValueError("Password must contain at least one lowercase letter")
        if not re.search(r"[A-Z]", v):
            raise ValueError("Password must contain at least one uppercase letter")
        if not re.search(r"[0-9]", v):
            raise ValueError("Password must contain at least one digit")
        if not re.search(r"[!@]", v):
            raise ValueError("Password must contain at least one special character (! or @)")
        if re.search(r"[^a-zA-Z0-9!@]", v):
            raise ValueError("Password can only contain letters, numbers, ! and @")
        return v

# ----- Schema untuk response -----
class UserResponse(UserBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)  # ganti class Config di Pydantic v1
