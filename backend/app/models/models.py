from datetime import datetime
from typing import Optional, List
from sqlalchemy import String, Integer, Float, Boolean, DateTime, ForeignKey, Text, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base

class Workspace(Base):
    __tablename__ = "workspaces"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    workspace_id: Mapped[int] = mapped_column(ForeignKey("workspaces.id"))
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)

class Business(Base):
    __tablename__ = "businesses"
    id: Mapped[int] = mapped_column(primary_key=True)
    place_id: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=True)
    name: Mapped[str] = mapped_column(String(255), index=True)
    category: Mapped[Optional[str]] = mapped_column(String(255))
    address: Mapped[Optional[str]] = mapped_column(Text)
    city: Mapped[Optional[str]] = mapped_column(String(255))
    state: Mapped[Optional[str]] = mapped_column(String(255))
    country: Mapped[Optional[str]] = mapped_column(String(255))
    phone: Mapped[Optional[str]] = mapped_column(String(50))
    website: Mapped[Optional[str]] = mapped_column(String(500))
    rating: Mapped[Optional[float]] = mapped_column(Float)
    review_count: Mapped[Optional[int]] = mapped_column(Integer)
    latitude: Mapped[Optional[float]] = mapped_column(Float)
    longitude: Mapped[Optional[float]] = mapped_column(Float)
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)

    leads = relationship("Lead", back_populates="business")

class Lead(Base):
    __tablename__ = "leads"
    id: Mapped[int] = mapped_column(primary_key=True)
    workspace_id: Mapped[int] = mapped_column(ForeignKey("workspaces.id"))
    business_id: Mapped[int] = mapped_column(ForeignKey("businesses.id"))
    search_job_id: Mapped[Optional[int]] = mapped_column(ForeignKey("search_jobs.id"), nullable=True, index=True)
    status: Mapped[str] = mapped_column(String(50), default="NEW") # NEW, QUALIFIED, CONTACTED, etc.
    priority: Mapped[Optional[str]] = mapped_column(String(50)) # HOT, HIGH, MEDIUM, LOW, SKIP
    score: Mapped[Optional[int]] = mapped_column(Integer)
    last_contacted_at: Mapped[Optional[datetime]] = mapped_column(DateTime)
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(default=datetime.utcnow, onupdate=datetime.utcnow)

    business = relationship("Business", back_populates="leads")
    search_job = relationship("SearchJob", back_populates="leads")
    analysis = relationship("WebsiteAnalysis", back_populates="lead", uselist=False)
    scores = relationship("LeadScore", back_populates="lead", uselist=False)
    findings = relationship("AIFinding", back_populates="lead")
    opportunities = relationship("Opportunity", back_populates="lead")

class WebsiteAnalysis(Base):
    __tablename__ = "website_analyses"
    id: Mapped[int] = mapped_column(primary_key=True)
    lead_id: Mapped[int] = mapped_column(ForeignKey("leads.id"), unique=True)
    analyzed_url: Mapped[str] = mapped_column(String(500))
    pages_crawled: Mapped[int] = mapped_column(Integer, default=0)
    has_contact_form: Mapped[bool] = mapped_column(Boolean, default=False)
    has_booking_system: Mapped[bool] = mapped_column(Boolean, default=False)
    has_chat_widget: Mapped[bool] = mapped_column(Boolean, default=False)
    emails: Mapped[Optional[str]] = mapped_column(Text) # JSON string or comma separated
    social_links: Mapped[Optional[str]] = mapped_column(Text) # JSON string
    quality_score: Mapped[Optional[int]] = mapped_column(Integer) # 0-100
    raw_data: Mapped[Optional[str]] = mapped_column(Text) # Can be JSON representation
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)

    lead = relationship("Lead", back_populates="analysis")

class AIFinding(Base):
    __tablename__ = "ai_findings"
    id: Mapped[int] = mapped_column(primary_key=True)
    lead_id: Mapped[int] = mapped_column(ForeignKey("leads.id"))
    finding: Mapped[str] = mapped_column(Text)
    evidence: Mapped[str] = mapped_column(Text)
    confidence: Mapped[int] = mapped_column(Integer) # 0-100
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)

    lead = relationship("Lead", back_populates="findings")

class Service(Base):
    __tablename__ = "services"
    id: Mapped[int] = mapped_column(primary_key=True)
    workspace_id: Mapped[int] = mapped_column(ForeignKey("workspaces.id"))
    name: Mapped[str] = mapped_column(String(255))
    description: Mapped[Optional[str]] = mapped_column(Text)

class Opportunity(Base):
    __tablename__ = "opportunities"
    id: Mapped[int] = mapped_column(primary_key=True)
    lead_id: Mapped[int] = mapped_column(ForeignKey("leads.id"))
    service_id: Mapped[int] = mapped_column(ForeignKey("services.id"))
    priority: Mapped[str] = mapped_column(String(50)) # HIGH, MEDIUM, LOW
    reason: Mapped[str] = mapped_column(Text)
    confidence: Mapped[int] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)

    lead = relationship("Lead", back_populates="opportunities")

class LeadScore(Base):
    __tablename__ = "lead_scores"
    id: Mapped[int] = mapped_column(primary_key=True)
    lead_id: Mapped[int] = mapped_column(ForeignKey("leads.id"), unique=True)
    business_quality: Mapped[int] = mapped_column(Integer, default=0)
    market_fit: Mapped[int] = mapped_column(Integer, default=0)
    website_opportunity: Mapped[int] = mapped_column(Integer, default=0)
    ai_opportunity: Mapped[int] = mapped_column(Integer, default=0)
    automation_opportunity: Mapped[int] = mapped_column(Integer, default=0)
    service_fit: Mapped[int] = mapped_column(Integer, default=0)
    business_value: Mapped[int] = mapped_column(Integer, default=0)
    contactability: Mapped[int] = mapped_column(Integer, default=0)
    location_fit: Mapped[int] = mapped_column(Integer, default=0)
    total_score: Mapped[int] = mapped_column(Integer, default=0)
    recommended_action: Mapped[Optional[str]] = mapped_column(String(100))

    lead = relationship("Lead", back_populates="scores")

class OutreachMessage(Base):
    __tablename__ = "outreach_messages"
    id: Mapped[int] = mapped_column(primary_key=True)
    lead_id: Mapped[int] = mapped_column(ForeignKey("leads.id"))
    type: Mapped[str] = mapped_column(String(50)) # EMAIL, LINKEDIN, CALL_SCRIPT, FOLLOW_UP
    content: Mapped[str] = mapped_column(Text)
    generated_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)

class Activity(Base):
    __tablename__ = "activities"
    id: Mapped[int] = mapped_column(primary_key=True)
    lead_id: Mapped[int] = mapped_column(ForeignKey("leads.id"))
    type: Mapped[str] = mapped_column(String(50)) # STATUS_CHANGE, NOTE, EMAIL_SENT, CALL_MADE
    description: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)

class FollowUp(Base):
    __tablename__ = "follow_ups"
    id: Mapped[int] = mapped_column(primary_key=True)
    lead_id: Mapped[int] = mapped_column(ForeignKey("leads.id"))
    due_date: Mapped[datetime] = mapped_column(DateTime)
    status: Mapped[str] = mapped_column(String(50), default="PENDING") # PENDING, COMPLETED, CANCELLED
    notes: Mapped[Optional[str]] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)

class SearchJob(Base):
    __tablename__ = "search_jobs"
    id: Mapped[int] = mapped_column(primary_key=True)
    workspace_id: Mapped[int] = mapped_column(ForeignKey("workspaces.id"))
    niche: Mapped[str] = mapped_column(String(255))
    location: Mapped[str] = mapped_column(String(255))
    status: Mapped[str] = mapped_column(String(50), default="RUNNING") # RUNNING, COMPLETED, FAILED
    total_found: Mapped[int] = mapped_column(Integer, default=0)
    analyzed: Mapped[int] = mapped_column(Integer, default=0)
    qualified: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)

    leads = relationship("Lead", back_populates="search_job")
