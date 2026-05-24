from fastapi import Depends
from sqlalchemy.orm import Session
from pwdlib import PasswordHash

from bbl_interview.core.exceptions import ValidationError
from bbl_interview.schemas.auth import RegisterUserRequestSchema
from bbl_interview.db.models.user import User
from bbl_interview.db.session import get_db
from bbl_interview.repositories.user_repo import UserRepo


class AuthService:
    password_hash = PasswordHash.recommended()
    algorithm = "HS256"

    def __init__(self, db: Session):
        self.db = db
        self.user_repo = UserRepo(db)        
        
    def validate_email_not_exists(self, email: str):
        user = self.user_repo.get_by_email(email)
        
        if user is not None:
            raise ValidationError("Email already exists.")

    def register_user(self, data: RegisterUserRequestSchema) -> User:
        user_data = {
            "email": data.email,
            "password": self.password_hash.hash(data.password)
        }
        
        with self.db.begin():
            self.validate_email_not_exists(data.email)
            
            user = self.user_repo.create(user_data)

        return  user

def get_auth_service(db: Session = Depends(get_db)):
    return AuthService(db)
        