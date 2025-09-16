from pydantic import BaseModel, EmailStr

# For registration request
class UserCreate(BaseModel):
    email: EmailStr
    password: str

# For response
class UserOut(BaseModel):
    id: int
    email: EmailStr
    is_active: bool

    class Config:
        orm_mode = True
