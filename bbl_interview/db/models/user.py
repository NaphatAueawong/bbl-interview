from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from bbl_interview.db.models.base_model import BaseModel


class User(BaseModel):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    email = Column(String(255), nullable=False, unique=True)
    password = Column(String, nullable=False)
    
    appointments = relationship("Appointment", back_populates="user")
