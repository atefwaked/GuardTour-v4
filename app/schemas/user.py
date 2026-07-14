from pydantic import BaseModel


class UserCreate(BaseModel):
    username: str
    password: str
    full_name: str
    email: str | None = None
    phone: str | None = None
    role: str = "viewer"
    is_active: bool = True


class UserUpdate(BaseModel):
    full_name: str
    email: str | None = None
    phone: str | None = None
    role: str
    is_active: bool


class UserResponse(BaseModel):
    id: int
    username: str
    full_name: str
    email: str | None = None
    phone: str | None = None
    role: str
    is_active: bool

    class Config:
        from_attributes = True