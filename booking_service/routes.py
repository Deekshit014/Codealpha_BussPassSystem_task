from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import uuid, os, asyncio
import asyncpg

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:pass@localhost:5432/busdb")

router = APIRouter()

class BookingRequest(BaseModel):
    user_id: str
    trip_id: str
    seat_id: str | None = None
    price_cents: int

async def get_conn():
    return await asyncpg.connect(DATABASE_URL)

@router.post("/bookings", status_code=201)
async def create_booking(req: BookingRequest):
    conn = await get_conn()
    tx = conn.transaction()
    await tx.start()
    try:
        # If seat_id provided: lock that seat row.
        if req.seat_id:
            seat_row = await conn.fetchrow(
                "SELECT id, is_available FROM seats WHERE id = $1 AND trip_id = $2 FOR UPDATE",
                req.seat_id, req.trip_id
            )
            if not seat_row:
                raise HTTPException(status_code=404, detail="Seat not found")
            if not seat_row["is_available"]:
                raise HTTPException(status_code=409, detail="Seat already taken")
            await conn.execute(
                "UPDATE seats SET is_available = FALSE WHERE id = $1", req.seat_id
            )
            seat_id = req.seat_id
        else:
            seat_row = await conn.fetchrow(
                "SELECT id FROM seats WHERE trip_id = $1 AND is_available = TRUE LIMIT 1 FOR UPDATE SKIP LOCKED",
                req.trip_id
            )
            if not seat_row:
                raise HTTPException(status_code=409, detail="No seats available")
            seat_id = seat_row["id"]
            await conn.execute(
                "UPDATE seats SET is_available = FALSE WHERE id = $1", seat_id
            )

        booking_id = str(uuid.uuid4())
        await conn.execute(
            """INSERT INTO bookings (id, user_id, trip_id, seat_id, status, price_cents, created_at, updated_at)
            VALUES ($1,$2,$3,$4,$5,$6, now(), now())""",
            booking_id, req.user_id, req.trip_id, seat_id, 'reserved', req.price_cents
        )
        await tx.commit()
        return {"booking_id": booking_id, "status": "reserved", "seat_id": seat_id}
    except HTTPException:
        await tx.rollback()
        raise
    except Exception as e:
        await tx.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        await conn.close()
