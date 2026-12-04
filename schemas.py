from pydantic import BaseModel, ConfigDict, EmailStr


class UserCreate(BaseModel):
    name: str
    surname: str
    email: str
    age: int


class UserResponse(BaseModel):
    id: int
    name: str
    surname: str
    email: str
    age: int

    model_config = ConfigDict(from_attributes=True)


class UserUpdate(BaseModel):
    name: str
    surname: str
    email: str
    age: int