from fastapi import FastAPI
from sqlalchemy import text

from .database import engine, Base
from . import models
from .routers import crimes


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Crime Analytics API")

app.include_router(crimes.router)

@app.get("/")
def root():
    return {"message": "Crime Analytics API is running 🚀"}

@app.get("/db-test")
def db_test():
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
    return {"message": "Database Connected Successfully ✅"}