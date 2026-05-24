from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from bbl_interview.db.models.base_model import BaseModel


class Appointment(BaseModel):
    __tablename__ = "appointments"
    
    id = Column(Integer, primary_key=True)
    timeslot = Column(String(255), nullable=False)
    user_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
    )
    
    user = relationship("User", back_populates="appointments")
