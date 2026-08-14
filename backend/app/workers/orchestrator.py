import asyncio
from typing import Dict, Any
from app.database import SessionLocal
from app.models.models import SearchJob, Business, Lead, WebsiteAnalysis, AIFinding, Opportunity, LeadScore
from app.services.places.client import GooglePlacesClient
from app.services.website.analyzer import WebsiteAnalyzer
from app.services.ai.factory import get_ai_provider
from app.services.scoring.scorer import LeadScorer

async def process_business(db, business_data: Dict[str, Any], workspace_id: int, job_id: int = None):
    business = db.query(Business).filter(Business.place_id == business_data["place_id"]).first()
    if not business:
        business = Business(
            place_id=business_data["place_id"],
            name=business_data["name"],
            address=business_data["address"],
            rating=business_data.get("rating"),
            review_count=business_data.get("review_count"),
            latitude=business_data.get("latitude"),
            longitude=business_data.get("longitude")
        )
        db.add(business)
        db.commit()
        db.refresh(business)

    lead = db.query(Lead).filter(Lead.business_id == business.id, Lead.workspace_id == workspace_id).first()
    if not lead:
        lead = Lead(workspace_id=workspace_id, business_id=business.id, search_job_id=job_id)
        db.add(lead)
        db.commit()
        db.refresh(lead)
        
    places_client = GooglePlacesClient()
    if not business.website or not business.phone:
        try:
            details = places_client.get_place_details(business.place_id)
            if details.get("website"): business.website = details["website"]
            if details.get("phone"): business.phone = details["phone"]
            db.commit()
        except Exception as e:
            print(f"Error fetching details for {business.name}: {e}")

    website_data = {}
    if business.website:
        analyzer = WebsiteAnalyzer()
        website_data = await analyzer.analyze(business.website)
        
        analysis = db.query(WebsiteAnalysis).filter(WebsiteAnalysis.lead_id == lead.id).first()
        if not analysis:
            analysis = WebsiteAnalysis(lead_id=lead.id)
            db.add(analysis)
        
        analysis.analyzed_url = website_data["analyzed_url"]
        analysis.pages_crawled = website_data["pages_crawled"]
        analysis.has_contact_form = website_data["signals"]["has_contact_form"]
        analysis.has_booking_system = website_data["signals"]["has_booking_system"]
        analysis.has_chat_widget = website_data["signals"]["has_chat_widget"]
        analysis.quality_score = website_data["quality_score"]
        db.commit()

    ai_provider = None
    ai_data = {"opportunities": []}
    try:
        ai_provider = get_ai_provider()
    except ValueError:
        print("No AI provider configured. Skipping AI analysis.")

    if ai_provider and website_data and website_data.get("pages_data"):
        try:
            combined_content = "\n\n".join([p["text"] for p in website_data["pages_data"][:2]])
            ai_findings = ai_provider.analyze_website(combined_content)
            
            for f in ai_findings.get("findings", []):
                finding_db = AIFinding(
                    lead_id=lead.id,
                    finding=f.get("finding", ""),
                    evidence=f.get("evidence", ""),
                    confidence=f.get("confidence", 0)
                )
                db.add(finding_db)
            db.commit()
            
            opportunities = ai_provider.detect_opportunities({"findings": ai_findings.get("findings", []), "signals": website_data.get("signals", {})})
            ai_data["opportunities"] = opportunities
            
            for opp in opportunities:
                opp_db = Opportunity(
                    lead_id=lead.id,
                    service_id=None, 
                    priority=opp.get("priority", "LOW"),
                    reason=opp.get("reason", ""),
                    confidence=opp.get("confidence", 0)
                )
                db.add(opp_db)
            db.commit()
            
        except Exception as e:
            print(f"AI Analysis error for {business.name}: {e}")

    scorer = LeadScorer()
    score_result = scorer.calculate_score(
        {"review_count": business.review_count, "rating": business.rating, "phone": business.phone},
        website_data,
        ai_data
    )
    
    lead.score = score_result["total_score"]
    lead.priority = score_result["priority"]
    db.commit()
    
    score_db = db.query(LeadScore).filter(LeadScore.lead_id == lead.id).first()
    if not score_db:
        score_db = LeadScore(lead_id=lead.id)
        db.add(score_db)
        
    for k, v in score_result["breakdown"].items():
        if hasattr(score_db, k):
            setattr(score_db, k, v)
    score_db.total_score = score_result["total_score"]
    score_db.recommended_action = score_result["recommended_action"]
    db.commit()
    return True


async def run_search_pipeline_async(job_id: int, request_data: dict, workspace_id: int):
    db = SessionLocal()
    try:
        job = db.query(SearchJob).filter(SearchJob.id == job_id).first()
        if not job:
            return
            
        places_client = GooglePlacesClient()
        businesses = places_client.search_businesses(
            query=request_data["niche"],
            location=request_data["location"],
            radius=request_data.get("radius", 50000),
            max_results=request_data.get("max_results", 20)
        )
        
        job.total_found = len(businesses)
        db.commit()
        
        for b_data in businesses:
            await process_business(db, b_data, workspace_id, job.id)
            job.analyzed += 1
            db.commit()
            
        job.status = "COMPLETED"
        db.commit()
        
    except Exception as e:
        print(f"Error in pipeline: {e}")
        job = db.query(SearchJob).filter(SearchJob.id == job_id).first()
        if job:
            job.status = "FAILED"
            db.commit()
    finally:
        db.close()

def run_search_pipeline(job_id: int, request_data: dict, workspace_id: int):
    asyncio.run(run_search_pipeline_async(job_id, request_data, workspace_id))
