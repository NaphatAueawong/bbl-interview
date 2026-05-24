from fastapi import FastAPI

from bbl_interview.api import auth, appointment
from bbl_interview.api.admin import apppointment as admin_apppointment
from bbl_interview.core.exceptions import (
    UserUnauthorized, 
    ValidationError, 
    AccesstokenInvalid,
    UserPermissionUnauthorized,
)
from bbl_interview.api.handlers import (
    user_unauthorized_error_handler, 
    validation_error_handler,
    access_token_error_handler,
    user_permission_error_handler,
)

app = FastAPI()

app.add_exception_handler(ValidationError, validation_error_handler)
app.add_exception_handler(UserUnauthorized, user_unauthorized_error_handler)
app.add_exception_handler(AccesstokenInvalid, access_token_error_handler)
app.add_exception_handler(UserPermissionUnauthorized, user_permission_error_handler)

app.include_router(auth.router, prefix="/api")
app.include_router(appointment.router, prefix="/api")
app.include_router(admin_apppointment.router, prefix="/api")
