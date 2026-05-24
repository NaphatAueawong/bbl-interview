from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from bbl_interview.project.settings import get_settings

setting = get_settings()

engine = create_engine(setting.DATABASE_URL)
Session = sessionmaker(bind=engine)

def get_db():
    db = Session()

    try:
        yield db
    finally:
        db.close()
