from fastapi import FastAPI
from .routes import router as booking_router

app = FastAPI(title="Bus Booking Service")
app.include_router(booking_router, prefix="/api/v1")
