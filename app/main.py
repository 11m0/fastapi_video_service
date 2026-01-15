from contextlib import asynccontextmanager
from datetime import datetime

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import check_db_connection, init_db, get_db
from app.models import Video, VideoStatus
from app.schemas import VideoCreate, VideoRead, VideoStatusUpdate


@asynccontextmanager
async def lifespan(fastapi_app: FastAPI):
    check_db_connection()
    init_db()
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/videos", response_model=VideoRead)
def create_video(payload: VideoCreate, db: Session = Depends(get_db)):
    video = Video(**payload.model_dump(), status=VideoStatus.new)
    db.add(video)
    db.commit()
    db.refresh(video)
    return video

@app.get("/videos", response_model=list[VideoRead])
def list_videos(
    status: VideoStatus | None = None,
    camera_number: int | None = None,
    location: str | None = None,
    start_time_from: datetime | None = None,
    start_time_to: datetime | None = None,
    db: Session = Depends(get_db),
):
    query = db.query(Video)

    if status is not None:
        query = query.filter(Video.status == status)

    if camera_number is not None:
        query = query.filter(Video.camera_number == camera_number)

    if location is not None:
        query = query.filter(Video.location == location)

    if start_time_from is not None:
        query = query.filter(Video.start_time >= start_time_from)

    if start_time_to is not None:
        query = query.filter(Video.start_time <= start_time_to)

    return query.all()

@app.get("/videos/{video_id}", response_model=VideoRead)
def get_video(video_id: int, db: Session = Depends(get_db)):
    video = db.query(Video).filter(Video.id == video_id).first()
    if video is None:
        raise HTTPException(status_code=404, detail="Video not found")
    return video

@app.patch("/videos/{video_id}/status", response_model=VideoRead)
def update_video_status(
    video_id: int,
    payload: VideoStatusUpdate,
    db: Session = Depends(get_db),
):
    video = db.query(Video).filter(Video.id == video_id).first()
    if video is None:
        raise HTTPException(status_code=404, detail="Video not found")

    video.status = payload.status
    db.commit()
    db.refresh(video)
    return video
