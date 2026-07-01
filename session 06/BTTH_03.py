from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, BeforeValidator
from typing import Annotated, Optional

app = FastAPI()

rooms = [
    {"id": 1, "code": "R101", "name": "Room 101", "capacity": 30, "status": "AVAILABLE"},
    {"id": 2, "code": "R102", "name": "Room 102", "capacity": 20, "status": "AVAILABLE"},
    {"id": 3, "code": "R103", "name": "Room 103", "capacity": 40, "status": "MAINTENANCE"}
]

room_bookings = [
    {
        "id": 1,
        "room_id": 1,
        "class_name": "Python Basic",
        "student_count": 25,
        "date": "2026-07-01",
        "slot": "MORNING"
    }
]

VALID_STATUS = {"AVAILABLE", "IN_USE", "MAINTENANCE"}
VALID_SLOT = {"MORNING", "AFTERNOON", "EVENING"}

class RoomCreate(BaseModel):
    code: Annotated[str, BeforeValidator(lambda s: s.upper() if isinstance(s, str) else s)]
    name: str = Field(min_length=1)
    capacity: int = Field(gt=0)
    status: str

class RoomBookingCreate(BaseModel):
    room_id: int
    class_name: str = Field(min_length=1)
    student_count: int = Field(gt=0)
    date: str
    slot: str


@app.post("/rooms")
def create_room(room: RoomCreate):
    for r in rooms:
        if r["code"] == room.code:
            raise HTTPException(status_code=409, detail="Room code already exists")

    if room.status not in VALID_STATUS:
        raise HTTPException(status_code=400, detail="Invalid status")

    new_id = max((r["id"] for r in rooms), default=0) + 1

    new_room = {
        "id": new_id,
        **room.model_dump()
    }

    rooms.append(new_room)
    return new_room


@app.get("/rooms")
def get_rooms(
    keyword: Optional[str] = None,
    status: Optional[str] = None,
    min_capacity: Optional[int] = None
):
    result = rooms

    if keyword:
        keyword = keyword.lower()
        result = [
            r for r in result
            if keyword in r["code"].lower() or keyword in r["name"].lower()
        ]

    if status:
        result = [r for r in result if r["status"] == status]

    if min_capacity is not None:
        result = [r for r in result if r["capacity"] >= min_capacity]

    return result


@app.get("/rooms/{room_id}")
def get_room(room_id: int):
    room = next((r for r in rooms if r["id"] == room_id), None)
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")
    return room


@app.put("/rooms/{room_id}")
def update_room(room_id: int, payload: RoomCreate):
    room = next((r for r in rooms if r["id"] == room_id), None)
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")

    for r in rooms:
        if r["code"] == payload.code and r["id"] != room_id:
            raise HTTPException(status_code=409, detail="Room code already exists")

    if payload.status not in VALID_STATUS:
        raise HTTPException(status_code=400, detail="Invalid status")

    room.update(payload.model_dump())
    return room


@app.delete("/rooms/{room_id}")
def delete_room(room_id: int):
    room = next((r for r in rooms if r["id"] == room_id), None)
    if not room:
        raise HTTPException(status_code=404, detail="Room not found")

    rooms.remove(room)
    return {"message": "Deleted successfully"}


@app.post("/room-bookings")
def create_booking(booking: RoomBookingCreate):
    room = next((r for r in rooms if r["id"] == booking.room_id), None)

    if not room:
        raise HTTPException(status_code=404, detail="Room not found")

    if room["status"] != "AVAILABLE":
        raise HTTPException(status_code=400, detail="Room is not available")

    if booking.student_count > room["capacity"]:
        raise HTTPException(status_code=400, detail="Exceeds room capacity")

    if booking.slot not in VALID_SLOT:
        raise HTTPException(status_code=400, detail="Invalid slot")

    for b in room_bookings:
        if (
            b["room_id"] == booking.room_id and
            b["date"] == booking.date and
            b["slot"] == booking.slot
        ):
            raise HTTPException(status_code=409, detail="Room already booked at this time")

    new_id = max((b["id"] for b in room_bookings), default=0) + 1

    new_booking = {
        "id": new_id,
        **booking.model_dump()
    }

    room_bookings.append(new_booking)
    return new_booking


@app.get("/room-bookings")
def get_bookings():
    return room_bookings