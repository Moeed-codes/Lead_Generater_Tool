from fastapi import APIRouter, Depends, BackgroundTasks, HTTPException
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.schemas.schemas import SearchRequest, LeadListResponse, LeadDetailResponse, StatusUpdateRequest, SearchJobResponse, JobLeadResponse, OutreachRequest, OutreachResponse
from app.models.models import Workspace, Business, Lead, SearchJob, WebsiteAnalysis, LeadScore, AIFinding, Opportunity, OutreachMessage, Activity, FollowUp
from app.services.ai.factory import get_ai_provider

router = APIRouter(prefix="/api/leads", tags=["leads"])

@router.post("/search")
def search_leads(request: SearchRequest, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    workspace = db.query(Workspace).first()
    if not workspace:
        workspace = Workspace(name="DevVerse")
        db.add(workspace)
        db.commit()
        db.refresh(workspace)
        
    job = SearchJob(
        workspace_id=workspace.id,
        niche=request.niche,
        location=request.location
    )
    db.add(job)
    db.commit()
    db.refresh(job)
    
    from app.workers.orchestrator import run_search_pipeline
    background_tasks.add_task(run_search_pipeline, job.id, request.model_dump(), workspace.id)
    
    return {"message": "Search started", "job_id": job.id}

@router.get("/jobs/{job_id}", response_model=SearchJobResponse)
def get_job_status(job_id: int, db: Session = Depends(get_db)):
    job = db.query(SearchJob).filter(SearchJob.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    leads = db.query(Lead).filter(Lead.search_job_id == job_id).all()
    leads_data = []
    for lead in leads:
        leads_data.append({
            "id": lead.id,
            "business_name": lead.business.name if lead.business else "Unknown",
            "status": lead.status,
            "priority": lead.priority,
            "score": lead.score,
            "address": lead.business.address if lead.business else None,
            "city": lead.business.city if lead.business else None,
            "phone": lead.business.phone if lead.business else None,
            "website": lead.business.website if lead.business else None,
            "rating": lead.business.rating if lead.business else None,
            "review_count": lead.business.review_count if lead.business else None,
        })
    leads_data.sort(key=lambda x: (x['score'] or 0), reverse=True)
    return {
        "job_id": job.id,
        "niche": job.niche,
        "location": job.location,
        "status": job.status,
        "total_found": job.total_found,
        "analyzed": job.analyzed,
        "qualified": job.qualified,
        "leads": leads_data
    }

def _lead_context(lead: Lead) -> dict:
    business = lead.business
    analysis = lead.analysis
    scores = lead.scores
    return {
        "business_name": business.name if business else "the business",
        "address": business.address if business else None,
        "city": business.city if business else None,
        "phone": business.phone if business else None,
        "website": business.website if business else None,
        "rating": business.rating if business else None,
        "review_count": business.review_count if business else None,
        "priority": lead.priority,
        "score": lead.score,
        "website_signals": {
            "has_contact_form": analysis.has_contact_form if analysis else False,
            "has_booking_system": analysis.has_booking_system if analysis else False,
            "has_chat_widget": analysis.has_chat_widget if analysis else False,
            "quality_score": analysis.quality_score if analysis else None,
        },
        "score_breakdown": {
            "business_quality": scores.business_quality if scores else 0,
            "website_opportunity": scores.website_opportunity if scores else 0,
            "ai_opportunity": scores.ai_opportunity if scores else 0,
            "automation_opportunity": scores.automation_opportunity if scores else 0,
            "contactability": scores.contactability if scores else 0,
        },
    }

def _fallback_outreach(lead: Lead, method: str) -> str:
    ctx = _lead_context(lead)
    name = ctx["business_name"]
    city = ctx["city"] or "your area"
    rating_line = f" with a {ctx['rating']}-star rating from {ctx['review_count']} reviews" if ctx["rating"] else ""
    if method.upper() == "LINKEDIN":
        return (
            f"Hi {name} team,\n\n"
            f"I came across {name} ({city}) and was impressed{rating_line}.\n\n"
            f"Many businesses in your industry lose customers after hours because their website can't answer questions or book appointments automatically. We build AI assistants that handle inquiries 24/7 and turn website visitors into booked clients.\n\n"
            f"Would you be open to a quick chat this week? Happy to share some examples.\n\n"
            f"Best regards,\n[Your Name] · [Your Company]"
        )
    return (
        f"Subject: Helping {name} win more customers with AI & automation\n\n"
        f"Hi {name} team,\n\n"
        f"I found {name} in {city}{rating_line} — you're clearly doing great work.\n\n"
        f"I help businesses like yours grow by adding an AI assistant and modern website upgrades, so you can capture inquiries, book appointments, and follow up automatically around the clock.\n\n"
        f"Would you be open to a quick 15-minute call next week to see if it's a good fit?\n\n"
        f"Best regards,\n[Your Name] · [Your Company]"
    )

def _fallback_call_script(lead: Lead) -> str:
    ctx = _lead_context(lead)
    name = ctx["business_name"]
    city = ctx["city"] or "your area"
    return (
        f"[Opening]\n"
        f"Hi, is this {name}? My name is [Your Name] from [Your Company]. How are you today?\n\n"
        f"[Reason for call]\n"
        f"I'm calling because we help businesses like {name} in {city} win more customers online. Your business came up as one that's really well-reviewed, so I wanted to reach out.\n\n"
        f"[Problem]\n"
        f"Customers are searching for your services online, often after hours. Without an AI assistant or a way to book appointments automatically on your website, many of those potential customers end up going to a competitor.\n\n"
        f"[Solution]\n"
        f"We build AI assistants that answer questions, capture contact details, and schedule appointments 24/7 — so you never miss a lead again.\n\n"
        f"[Question]\n"
        f"Would you be open to a quick 15-minute call this week to see if this is a fit?\n\n"
        f"[Close]\n"
        f"Great — I'll send over a short email with more details. Thanks for your time!"
    )

@router.post("/{id}/outreach", response_model=OutreachResponse)
def generate_outreach(id: int, request: OutreachRequest, db: Session = Depends(get_db)):
    lead = db.query(Lead).filter(Lead.id == id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")

    method = (request.method or "EMAIL").upper()
    if method not in ("EMAIL", "LINKEDIN"):
        raise HTTPException(status_code=400, detail="method must be EMAIL or LINKEDIN")

    lead_data = _lead_context(lead)
    service = "AI assistant and automation services"
    content = None
    try:
        provider = get_ai_provider()
        content = provider.generate_outreach(lead_data, service, method.lower())
        if not content:
            content = _fallback_outreach(lead, method)
    except Exception:
        content = _fallback_outreach(lead, method)

    db.add(OutreachMessage(lead_id=lead.id, type=method, content=content))
    db.commit()
    return {"type": method, "content": content}

@router.post("/{id}/call-script", response_model=OutreachResponse)
def generate_call_script(id: int, db: Session = Depends(get_db)):
    lead = db.query(Lead).filter(Lead.id == id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")

    lead_data = _lead_context(lead)
    service = "AI assistant and automation services"
    content = None
    try:
        provider = get_ai_provider()
        content = provider.generate_call_script(lead_data, service)
        if not content:
            content = _fallback_call_script(lead)
    except Exception:
        content = _fallback_call_script(lead)

    db.add(OutreachMessage(lead_id=lead.id, type="CALL_SCRIPT", content=content))
    db.commit()
    return {"type": "CALL_SCRIPT", "content": content}

@router.get("", response_model=list[LeadListResponse])
def get_leads(db: Session = Depends(get_db)):
    leads = db.query(Lead).all()
    results = []
    for lead in leads:
        results.append({
            "id": lead.id,
            "business_name": lead.business.name if lead.business else "Unknown",
            "status": lead.status,
            "priority": lead.priority,
            "score": lead.score,
            "created_at": lead.created_at
        })
    results.sort(key=lambda x: (x['score'] or 0), reverse=True)
    return results

@router.get("/{id}", response_model=LeadDetailResponse)
def get_lead(id: int, db: Session = Depends(get_db)):
    lead = db.query(Lead).filter(Lead.id == id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    return lead

@router.patch("/{id}/status")
def update_status(id: int, request: StatusUpdateRequest, db: Session = Depends(get_db)):
    lead = db.query(Lead).filter(Lead.id == id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    
    lead.status = request.status
    db.commit()
    return {"message": "Status updated"}

@router.delete("/{id}")
def delete_lead(id: int, db: Session = Depends(get_db)):
    lead = db.query(Lead).filter(Lead.id == id).first()
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")
    
    db.query(WebsiteAnalysis).filter(WebsiteAnalysis.lead_id == id).delete()
    db.query(LeadScore).filter(LeadScore.lead_id == id).delete()
    db.query(AIFinding).filter(AIFinding.lead_id == id).delete()
    db.query(Opportunity).filter(Opportunity.lead_id == id).delete()
    db.query(OutreachMessage).filter(OutreachMessage.lead_id == id).delete()
    db.query(Activity).filter(Activity.lead_id == id).delete()
    db.query(FollowUp).filter(FollowUp.lead_id == id).delete()
    
    business_id = lead.business_id
    db.delete(lead)
    db.commit()
    
    remaining = db.query(Lead).filter(Lead.business_id == business_id).first()
    if not remaining:
        business = db.query(Business).filter(Business.id == business_id).first()
        if business:
            db.delete(business)
            db.commit()
    
    return {"message": "Lead deleted", "id": id}
