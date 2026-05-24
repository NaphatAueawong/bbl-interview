from typing import Annotated
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer

from bbl_interview.db.models.user import User
from bbl_interview.core.auth_service import AuthService, get_auth_service

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")


async def verify_access_token(
    token: str = Depends(oauth2_scheme), 
    auth_service: AuthService = Depends(get_auth_service)
): 
    return auth_service.verify_access_token(token)

VerifyUser = Annotated[User, Depends(verify_access_token)]
