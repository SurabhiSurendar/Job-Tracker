# db.py  (drop-in replacement)

from sqlalchemy import (
    create_engine, Column, Integer, String, Text, Date, DateTime, Boolean, func, text
)
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("sqlite:///data/app.db", connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class Application(Base):
    __tablename__ = "applications"
    id = Column(Integer, primary_key=True)
    title = Column(String(160), nullable=False)
    company = Column(String(160), nullable=False)
    location = Column(String(160), default="")
    source_url = Column(String(500), default="")
    deadline = Column(Date, nullable=True)
    status = Column(String(32), default="Saved")  # Saved, Applied, OA, Interview, Offer, Rejected
    priority = Column(String(16), default="M")    # H/M/L
    jd_text = Column(Text, default="")
    jd_skills = Column(Text, default="")          # comma-separated
    resume_match = Column(Integer, default=0)     # 0-100
    notes = Column(Text, default="")
    is_deleted = Column(Boolean, default=False)   # <- soft delete
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, onupdate=func.now(), server_default=func.now())

def init_db():
    # create tables
    Base.metadata.create_all(bind=engine)

    # lightweight migration: add is_deleted if it's missing
    with engine.begin() as conn:
        cols = [row[1] for row in conn.execute(text("PRAGMA table_info(applications)"))]
        if "is_deleted" not in cols:
            conn.execute(text("ALTER TABLE applications ADD COLUMN is_deleted INTEGER DEFAULT 0"))

def get_session():
    return SessionLocal()
