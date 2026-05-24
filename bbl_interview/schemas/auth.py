from typing import Optional
from pydantic import BaseModel, EmailStr

class Token(BaseModel):
    access_token: str
    token_type: str
class RegisterUserRequestSchema(BaseModel):
    email: EmailStr
    password: str    
    is_admin: Optional[bool] = None

class RegisterUserResponseSchema(BaseModel):
    id: int
    
class LoginRequestSchema(RegisterUserRequestSchema):
    pass

class LoginResponseSchema(Token):
    pass
