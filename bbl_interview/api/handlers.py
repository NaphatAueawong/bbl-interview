from collections import defaultdict


from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError


from bbl_interview.core.exceptions import ValidationError


async def validation_error_handler(request: Request, exc: ValidationError):
    return JSONResponse(
        status_code=422,
        content={"message": exc.args[0] if len(exc.args) > 0 else "The given data was invalid."},
    )
