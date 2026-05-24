from collections import defaultdict

from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

from bbl_interview.core.exceptions import ValidationError, UserUnauthorized, UserPermissionUnauthorized


async def validation_error_handler(request: Request, exc: ValidationError):
    return JSONResponse(
        status_code=422,
        content={"message": exc.args[0] if len(exc.args) > 0 else "the given data was invalid."},
    )
    

async def user_unauthorized_error_handler(request: Request, exc: UserUnauthorized):
    return JSONResponse(
        status_code=401,
        content={"message": "incorrect email or password"},
    )
    

async def user_permission_error_handler(request: Request, exc: UserPermissionUnauthorized):
    return JSONResponse(
        status_code=403,
        content={"message": "permission denied"},
    )
    

async def access_token_error_handler(request: Request, exc: UserUnauthorized):
    return JSONResponse(
        status_code=400,
        content={"message": exc.args[0] if len(exc.args[0]) > 0 else "access token invalid"},
    )

