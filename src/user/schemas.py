from pydantic import BaseModel, Field, EmailStr


class UserBase(BaseModel):
    username: str = Field(min_length=3)

class UserCreate(UserBase):
    email: EmailStr
    password: str = Field(min_length=8)