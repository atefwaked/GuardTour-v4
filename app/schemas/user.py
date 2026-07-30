from pydantic import BaseModel, ConfigDict


class UserBase(BaseModel):
    username: str
    full_name: str
    email: str | None = None
    phone: str | None = None
    role: str = "viewer"
    is_active: bool = True


class UserCreate(UserBase):
    password: str


class UserUpdate(BaseModel):
    full_name: str
    email: str | None = None
    phone: str | None = None
    role: str
    is_active: bool


class UserPasswordChange(BaseModel):
    password: str


class UserResponse(UserBase):
    id: int
    last_login: object | None = None

    model_config = ConfigDict(from_attributes=True)
