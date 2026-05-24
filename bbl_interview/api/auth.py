from fastapi import APIRouter, Depends

from bbl_interview.schemas.auth import (
    RegisterUserRequestSchema,
    RegisterUserResponseSchema,
)
from bbl_interview.core.auth_service import AuthService, get_auth_service

router = APIRouter(prefix="/auth")

@router.post("/register", response_model=RegisterUserResponseSchema)
async def register_user(
    request: RegisterUserRequestSchema,
    auth_service: AuthService = Depends(get_auth_service)
):
    user = auth_service.register_user(request)
    
    return user


@router.post("/login")
async def login():
    pass
