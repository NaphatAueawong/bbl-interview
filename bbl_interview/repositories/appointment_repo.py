from typing import Dict, Any, List
from sqlalchemy.orm import Session, selectinload

from bbl_interview.db.models.user import User
from bbl_interview.db.models.appointment import Appointment

class AppointmentRepo:
    def __init__(self, db: Session):
        self.db = db
        
    def create(self, user: User, data: Dict[str, Any]) -> Appointment:
        allow_fields = {"timeslot"}
        
        appointment = Appointment(
            user=user, 
            **{k: v for k, v in data.items() if k in  allow_fields}
        )
        self.db.add(appointment)

        return appointment
    
    def get_listing(self) -> List[Appointment]:
        return self.db.query(Appointment).options(selectinload(Appointment.user)).all()

    def get_by_user_id(self, user_id: int) -> List[Appointment]:
        return self.db.query(Appointment).filter(Appointment.user_id == user_id).all()
