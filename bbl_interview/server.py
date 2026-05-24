from fastapi import FastAPI

from bbl_interview.api import auth

app = FastAPI()

app.include_router(auth.router, prefix="/api")
