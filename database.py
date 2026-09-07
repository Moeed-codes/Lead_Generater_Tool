import os
from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean, Text
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()

class Lead(Base):
    __tablename__ = 'leads'

    id = Column(Integer, primary_key=True)
    place_id = Column(String, unique=True, index=True) # To avoid duplicates
    name = Column(String)
    address = Column(String)
    phone = Column(String)
    category = Column(String)
    star_rating = Column(Float)
    review_count = Column(Integer)
    website = Column(String)
    maps_link = Column(String)
    
    # Website Analysis
    mobile_friendly = Column(Boolean, nullable=True)
    load_speed = Column(Float, nullable=True) # e.g. Lighthouse performance score
    has_chat = Column(Boolean, nullable=True)
    has_booking = Column(Boolean, nullable=True)
    has_ecommerce = Column(Boolean, nullable=True)
    
    # AI Scoring
    service_tag = Column(String, nullable=True)
    score = Column(Integer, nullable=True)
    pitch = Column(Text, nullable=True)
    
    # User interaction
    status = Column(String, default="Not Contacted") # Not Contacted / Contacted / Replied

def init_db(db_path="sqlite:///leads.db"):
    engine = create_engine(db_path)
    Base.metadata.create_all(engine)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    return engine, SessionLocal

def get_db_session():
    engine, SessionLocal = init_db()
    return SessionLocal()
