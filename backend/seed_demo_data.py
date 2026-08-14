from app.database import SessionLocal
from app.models.models import Workspace, Business, Lead, LeadScore
from datetime import datetime

def seed():
    db = SessionLocal()
    
    workspace = db.query(Workspace).filter(Workspace.name == "DevVerse").first()
    if not workspace:
        workspace = Workspace(name="DevVerse")
        db.add(workspace)
        db.commit()
        db.refresh(workspace)
        
    demo_businesses = [
        {"name": "DEMO DATA - Acme Dental", "address": "123 Fake St, Houston, TX", "phone": "555-0101", "rating": 4.5, "review_count": 120, "score": 94, "priority": "HOT", "status": "NEW", "action": "CALL TODAY"},
        {"name": "DEMO DATA - BuildIt Contractors", "address": "456 Builder Ave, Austin, TX", "phone": "555-0102", "rating": 3.8, "review_count": 45, "score": 78, "priority": "HIGH", "status": "CONTACTED", "action": "CONTACT TODAY"},
        {"name": "DEMO DATA - Zen Spa", "address": "789 Relax Blvd, Dallas, TX", "phone": "555-0103", "rating": 4.9, "review_count": 300, "score": 85, "priority": "HIGH", "status": "NEW", "action": "CONTACT TODAY"},
        {"name": "DEMO DATA - TechFix Repairs", "address": "101 Circuit Way, Austin, TX", "phone": "555-0104", "rating": 4.1, "review_count": 60, "score": 65, "priority": "MEDIUM", "status": "NEW", "action": "RESEARCH MORE"},
        {"name": "DEMO DATA - Speedy Lube", "address": "202 Auto Ln, Houston, TX", "phone": "555-0105", "rating": 3.5, "review_count": 15, "score": 45, "priority": "LOW", "status": "SKIP", "action": "LOW PRIORITY"},
        {"name": "DEMO DATA - Fresh Cuts Salon", "address": "303 Style St, San Antonio, TX", "phone": "555-0106", "rating": 4.7, "review_count": 210, "score": 92, "priority": "HOT", "status": "REPLIED", "action": "CALL TODAY"},
        {"name": "DEMO DATA - Green Thumb Landscaping", "address": "404 Earth Rd, Dallas, TX", "phone": "555-0107", "rating": 4.2, "review_count": 80, "score": 70, "priority": "MEDIUM", "status": "NEW", "action": "RESEARCH MORE"},
        {"name": "DEMO DATA - Secure Storage", "address": "505 Box Ave, Houston, TX", "phone": "555-0108", "rating": 3.9, "review_count": 35, "score": 55, "priority": "LOW", "status": "NEW", "action": "LOW PRIORITY"},
        {"name": "DEMO DATA - Happy Paws Vet", "address": "606 Pet Ln, Austin, TX", "phone": "555-0109", "rating": 4.8, "review_count": 150, "score": 88, "priority": "HIGH", "status": "MEETING", "action": "CONTACT TODAY"},
        {"name": "DEMO DATA - Prime Fitness", "address": "707 Gym Blvd, San Antonio, TX", "phone": "555-0110", "rating": 4.6, "review_count": 400, "score": 96, "priority": "HOT", "status": "WON", "action": "CALL TODAY"},
    ]
    
    for idx, b_data in enumerate(demo_businesses):
        # Prevent duplicate seeds
        if db.query(Business).filter(Business.name == b_data["name"]).first():
            continue
            
        business = Business(
            place_id=f"demo_place_{idx}",
            name=b_data["name"],
            address=b_data["address"],
            phone=b_data["phone"],
            rating=b_data["rating"],
            review_count=b_data["review_count"]
        )
        db.add(business)
        db.commit()
        db.refresh(business)
        
        lead = Lead(
            workspace_id=workspace.id,
            business_id=business.id,
            status=b_data["status"],
            priority=b_data["priority"],
            score=b_data["score"]
        )
        db.add(lead)
        db.commit()
        db.refresh(lead)
        
        score_db = LeadScore(
            lead_id=lead.id,
            total_score=b_data["score"],
            recommended_action=b_data["action"]
        )
        db.add(score_db)
        db.commit()

    print("Seeded 10 demo businesses successfully!")

if __name__ == "__main__":
    seed()
