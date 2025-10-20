FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt /app/
RUN pip install --upgrade pip && pip install -r requirements.txt
COPY booking_service /app/booking_service
EXPOSE 8000
CMD ["uvicorn", "booking_service.main:app", "--host", "0.0.0.0", "--port", "8000"]
