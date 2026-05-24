from typing import List
from fastapi import Depends
from sqlalchemy.orm import Session

from bbl_interview.db.models.user import User
from bbl_interview.db.models.appointment import Appointment
from bbl_interview.repositories.user_repo import UserRepo
from bbl_interview.repositories.appointment_repo import AppointmentRepo
from bbl_interview.db.session import get_db
from bbl_interview.schemas.appointment import CreateAppointmentRequestSchema

class AppointmentService:
    def __init__(self, db: Session):
        self.db = db
        self.user_repo = UserRepo(db)
        self.appointment_repo = AppointmentRepo(db)

    def create_appointment(self, user: User, data: CreateAppointmentRequestSchema) -> Appointment:
        appointment_data = {"timeslot": data.timeslot}
        
        appointment = self.appointment_repo.create(user, appointment_data)
        self.db.commit()

        return  appointment
    
    def get_listing(self) -> List[Appointment]:
        appointments = self.appointment_repo.get_listing()
        
        return appointments
    
    def get_by_user(self, user: User) -> List[Appointment]:
        appointments = self.appointment_repo.get_by_user_id(user.id)
        
        return appointments

    
def get_appointment_service(db: Session = Depends(get_db)):
    return AppointmentService(db)
