from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class SearchRequest(BaseModel):
    niche: str
    location: str
    radius: Optional[int] = 50000
    max_results: Optional[int] = 20

class BusinessResponse(BaseModel):
    id: int
    name: str
    address: Optional[str]
    city: Optional[str]
    state: Optional[str]
    phone: Optional[str]
    website: Optional[str]
    rating: Optional[float]
    review_count: Optional[int]

    class Config:
        from_attributes = True

class LeadScoreResponse(BaseModel):
    business_quality: Optional[int] = 0
    website_opportunity: Optional[int] = 0
    ai_opportunity: Optional[int] = 0
    automation_opportunity: Optional[int] = 0
    contactability: Optional[int] = 0
    total_score: int
    recommended_action: Optional[str] = None
    
    class Config:
        from_attributes = True

class LeadListResponse(BaseModel):
    id: int
    business_name: str
    status: str
    priority: Optional[str]
    score: Optional[int]
    created_at: datetime

class LeadDetailResponse(BaseModel):
    id: int
    status: str
    priority: Optional[str]
    score: Optional[int]
    business: BusinessResponse
    scores: Optional[LeadScoreResponse]
    
    class Config:
        from_attributes = True

class StatusUpdateRequest(BaseModel):
    status: str

class OutreachRequest(BaseModel):
    method: str = "EMAIL"  # EMAIL or LINKEDIN

class OutreachResponse(BaseModel):
    type: str
    content: str

class JobLeadResponse(BaseModel):
    id: int
    business_name: str
    status: str
    priority: Optional[str] = None
    score: Optional[int] = None
    address: Optional[str] = None
    city: Optional[str] = None
    phone: Optional[str] = None
    website: Optional[str] = None
    rating: Optional[float] = None
    review_count: Optional[int] = None

class SearchJobResponse(BaseModel):
    job_id: int
    niche: str
    location: str
    status: str
    total_found: int
    analyzed: int
    qualified: int
    leads: List[JobLeadResponse]
