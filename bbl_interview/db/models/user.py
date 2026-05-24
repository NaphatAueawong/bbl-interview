from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship

from bbl_interview.db.models.base_model import BaseModel


class User(BaseModel):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    email = Column(String(255), nullable=False, unique=True)
    password = Column(String, nullable=False)
    is_admin = Column(Boolean, default=False)
    
    appointments = relationship("Appointment", back_populates="user")
