from pydantic import BaseModel
from bbl_interview.schemas.appointment import GetAppointmentResposeSchema


class AdminGetAppointmentResposeSchema(GetAppointmentResposeSchema):
    class _User(BaseModel):
        email: str

    user_id: int
    user: _User
