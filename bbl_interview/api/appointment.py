from typing import List
from fastapi import APIRouter, Depends

from bbl_interview.db.models.user import User
from bbl_interview.api.dependencies import verify_access_token, VerifyUser
from bbl_interview.core.appointment_service import AppointmentService, get_appointment_service
from bbl_interview.schemas.appointment import (
    CreateAppointmentRequestSchema, 
    CreateAppointmentResponseSchema,
    GetAppointmentResposeSchema,
)


router = APIRouter(prefix="/appointments", dependencies=[Depends(verify_access_token)])

@router.get("", response_model=List[GetAppointmentResposeSchema])
async def get_appointment_listing(
    user: VerifyUser,
    appointment_service: AppointmentService = Depends(get_appointment_service)
):
    appointments = appointment_service.get_by_user(user)
    
    return appointments

@router.post("/create", response_model=CreateAppointmentResponseSchema)
async def create_appointment(
    request: CreateAppointmentRequestSchema,
    user: VerifyUser,
    appointment_service: AppointmentService = Depends(get_appointment_service)
):
    appointment = appointment_service.create_appointment(user, request)
    
    return appointment
