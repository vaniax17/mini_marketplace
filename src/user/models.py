from beanie import Document
from pydantic import EmailStr, Field


class User(Document):
    username: str
    email: EmailStr
    hashed_password: str