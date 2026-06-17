from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime

from database import Base


class URL(Base):
    __tablename__ = "urls"

    id = Column(Integer, primary_key=True, index=True)

    url = Column(String, nullable=False, unique=True)

    # Relationship to health checks
    health_checks = relationship(
        "HealthCheck",
        back_populates="url",
        cascade="all, delete-orphan"
    )


class HealthCheck(Base):
    __tablename__ = "health_checks"

    id = Column(Integer, primary_key=True, index=True)

    url_id = Column(
        Integer,
        ForeignKey("urls.id"),
        nullable=False
    )

    status_code = Column(Integer)

    response_time = Column(Float)

    timestamp = Column(
        DateTime,
        default=datetime.utcnow
    )

    url = relationship(
        "URL",
        back_populates="health_checks"
    )