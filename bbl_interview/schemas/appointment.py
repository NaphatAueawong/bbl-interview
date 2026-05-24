from pydantic import BaseModel


class CreateAppointmentRequestSchema(BaseModel):
    timeslot: str

class CreateAppointmentResponseSchema(BaseModel):
    id: int
    timeslot: str

class GetAppointmentResposeSchema(BaseModel):
    id: int
    timeslot: str