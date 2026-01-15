import enum
from sqlalchemy import Column, Integer, String, DateTime, Enum
from sqlalchemy.sql import func
from sqlalchemy.types import Interval

from app.db import Base


class VideoStatus(str, enum.Enum):
    new = "new"
    transcoded = "transcoded"
    recognized = "recognized"


class Video(Base):
    __tablename__ = "videos"

    id = Column(Integer, primary_key=True, index=True)
    video_path = Column(String, nullable=False)
    start_time = Column(DateTime(timezone=True), nullable=False)
    duration = Column(Interval, nullable=False)
    camera_number = Column(Integer, nullable=False, index=True)
    location = Column(String, nullable=False, index=True)
    status = Column(Enum(VideoStatus, name="video_status"), nullable=False, default=VideoStatus.new)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
