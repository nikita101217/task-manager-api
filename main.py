from fastapi import FastAPI
from database import engine, Base
import models.user
import models.task

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Manager API",
    description="A role based task management system",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "Task Manager API is running"}