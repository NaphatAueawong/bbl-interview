from pydantic import BaseModel, EmailStr

class RegisterUserRequestSchema(BaseModel):
    email: EmailStr
    password: str    

class RegisterUserResponseSchema(BaseModel):
    id: int
