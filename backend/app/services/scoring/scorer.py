from typing import Dict, Any

class LeadScorer:
    def calculate_score(self, business_data: Dict[str, Any], website_data: Dict[str, Any], ai_data: Dict[str, Any]) -> Dict[str, Any]:
        score = {
            "business_quality": 0,
            "market_fit": 10,
            "website_opportunity": 0,
            "ai_opportunity": 0,
            "automation_opportunity": 0,
            "service_fit": 0,
            "business_value": 0,
            "contactability": 0,
            "location_fit": 5,
        }

        review_count = business_data.get("review_count", 0) or 0
        rating = business_data.get("rating", 0) or 0
        if review_count > 50 and rating >= 4.0:
            score["business_quality"] = 10
        elif review_count > 10 and rating >= 3.5:
            score["business_quality"] = 7
        else:
            score["business_quality"] = 3

        has_phone = bool(business_data.get("phone"))
        signals = website_data.get("signals", {})
        has_email = bool(signals.get("emails"))
        has_contact_form = signals.get("has_contact_form", False)
        
        if has_phone and has_email:
            score["contactability"] = 10
        elif has_phone or has_contact_form or has_email:
            score["contactability"] = 7
        else:
            score["contactability"] = 3
            
        quality_score = website_data.get("quality_score", 100)
        if quality_score < 40:
            score["website_opportunity"] = 15
        elif quality_score < 70:
            score["website_opportunity"] = 10
        else:
            score["website_opportunity"] = 5

        opportunities = ai_data.get("opportunities", [])
        for opp in opportunities:
            srv_lower = opp.get("service", "").lower()
            priority = opp.get("priority", "LOW")
            
            opp_score = 15 if priority == "HIGH" else (10 if priority == "MEDIUM" else 5)
            
            if "ai" in srv_lower or "chatbot" in srv_lower or "receptionist" in srv_lower:
                score["ai_opportunity"] = max(score["ai_opportunity"], opp_score)
            if "automation" in srv_lower:
                score["automation_opportunity"] = max(score["automation_opportunity"], opp_score)
                
            score["service_fit"] = min(10, score["service_fit"] + 5)

        if review_count > 100:
            score["business_value"] = 10
        elif review_count > 20:
            score["business_value"] = 7
        else:
            score["business_value"] = 4
            
        total_score = sum(score.values())
        
        if total_score >= 90:
            priority = "HOT"
            action = "CALL TODAY"
        elif total_score >= 75:
            priority = "HIGH"
            action = "CONTACT TODAY"
        elif total_score >= 60:
            priority = "MEDIUM"
            action = "RESEARCH MORE"
        elif total_score >= 40:
            priority = "LOW"
            action = "LOW PRIORITY"
        else:
            priority = "SKIP"
            action = "SKIP"

        return {
            "breakdown": score,
            "total_score": total_score,
            "priority": priority,
            "recommended_action": action
        }
