from typing import List
from fastapi import APIRouter, Depends

from bbl_interview.db.models.user import User
from bbl_interview.api.dependencies import verify_access_token, VerifyUser
from bbl_interview.core.appointment_service import AppointmentService, get_appointment_service
from bbl_interview.schemas.admin.appointment import AdminGetAppointmentResposeSchema
from bbl_interview.core.exceptions import UserPermissionUnauthorized


router = APIRouter(prefix="/admin/appointments", dependencies=[Depends(verify_access_token)])

@router.get("", response_model=List[AdminGetAppointmentResposeSchema])
async def get_appointment_listing(
    user: VerifyUser,
    appointment_service: AppointmentService = Depends(get_appointment_service)
):
    if not user.is_admin:
        raise UserPermissionUnauthorized()
    
    appointments = appointment_service.get_listing()
    
    return appointments