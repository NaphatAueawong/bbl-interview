from typing import Dict, Optional
from sqlalchemy.orm import Session

from bbl_interview.db.models.user import User

class UserRepo:
    def __init__(self, db: Session):
        self.db = db
        
    def get_by_email(self, email: str) -> Optional[User]:
        user = self.db.query(User).filter(User.email == email).first()
        
        return user
        
    def create(self, data: Dict) -> User:
        allow_fields = {"email", "password", "is_admin"}
        
        user = User(**{k: v for k, v in data.items() if k in  allow_fields})
        self.db.add(user)
        
        return user
