from pydantic import BaseModel, EmailStr

#schema for new user creation

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    username: str
    role: str

#schema for user login

class UserLogin(BaseModel):
    email: EmailStr
    password: str



