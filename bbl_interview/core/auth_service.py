import jwt
from typing import Optional
from datetime import timedelta, datetime, timezone

from fastapi import Depends
from sqlalchemy.orm import Session
from pwdlib import PasswordHash
from jwt.exceptions import InvalidTokenError, ExpiredSignatureError

from bbl_interview.core.exceptions import ValidationError, UserUnauthorized, AccesstokenInvalid
from bbl_interview.schemas.auth import RegisterUserRequestSchema, LoginRequestSchema
from bbl_interview.db.models.user import User
from bbl_interview.db.session import get_db
from bbl_interview.repositories.user_repo import UserRepo
from bbl_interview.schemas.auth import Token
from bbl_interview.project.settings import Settings, get_settings


class AuthService:
    password_hash = PasswordHash.recommended()
    algorithm = "HS256"

    def __init__(self, db: Session, settings: Settings):
        self.db = db
        self.settings = settings
        self.user_repo = UserRepo(db)        
        
    def _validate_email_not_exists(self, email: str):
        user = self.user_repo.get_by_email(email)
        
        if user is not None:
            raise ValidationError("email already exists.")
        
    def _is_valid_password(self, password, hashed_password) -> bool:
        return self.password_hash.verify(password, hashed_password)

    def _authenticate_user(self, email: str, password: str) -> Optional[User]:
        user = self.user_repo.get_by_email(email)
        
        if user and self._is_valid_password(password, user.password):
            return user

        return None

    def _create_access_token(self, user: User) -> str:
        data = {
            "sub": user.email,
            "exp": datetime.now(timezone.utc) + timedelta(minutes=self.settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        }
        encoded_jwt = jwt.encode(data, self.settings.APP_SECRET_KEY, algorithm=self.algorithm)

        return encoded_jwt

    def register_user(self, data: RegisterUserRequestSchema) -> User:
        user_data = {
            "email": data.email,
            "password": self.password_hash.hash(data.password),
            "is_admin": data.is_admin,
        }

        self._validate_email_not_exists(data.email)
        user = self.user_repo.create(user_data)
        self.db.commit()

        return  user

    def login_for_access_token(self, data: LoginRequestSchema) -> Token:
        user = self._authenticate_user(data.email, data.password)
        if user is None:
            raise UserUnauthorized()        
        
        access_token = self._create_access_token(user)

        return Token(access_token=access_token, token_type="bearer")
    
    def verify_access_token(self, token: str) -> User:
        try:
            payload = jwt.decode(token, self.settings.APP_SECRET_KEY, algorithms=[self.algorithm])
            email = payload.get("sub")
        except ExpiredSignatureError:
            raise AccesstokenInvalid("access token expired")
        except InvalidTokenError:
            raise AccesstokenInvalid()
        
        if email is not None:
            user = self.user_repo.get_by_email(email)
            
            if user is None:
                raise AccesstokenInvalid()
            
            return user

        raise AccesstokenInvalid()
    

def get_auth_service(db: Session = Depends(get_db), settings: Settings = Depends(get_settings)):
    return AuthService(db, settings)
        