from fastapi import FastAPI
from backend.routers import tickets

app = FastAPI()

app.include_router(tickets.router)