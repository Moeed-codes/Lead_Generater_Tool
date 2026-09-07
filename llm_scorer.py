import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# Initialize the OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def score_lead(lead_data):
    """
    Takes a dictionary of lead data and uses OpenAI to determine the best service tag,
    a lead score (1-100), and a personalized pitch.
    """
    if not os.getenv("OPENAI_API_KEY"):
        return {
            "service_tag": "Unknown",
            "score": 0,
            "pitch": "OpenAI API key missing."
        }
        
    system_prompt = """
    You are an expert sales strategist for a Web & AI agency. Your goal is to analyze data for a local business and recommend the best service to pitch.
    
    Service Categories:
    - Full-Stack Website : The business has no website, or it's a severely broken/outdated one, or they clearly need online booking/e-commerce but don't have it.
    - Frontend / Redesign : The business has a website, but it is slow (load speed < 50), outdated, or not mobile-friendly.
    - AI Chatbot : The business has high review volume/customer interaction but lacks a chat widget on their site (especially clinics, salons, restaurants, real estate).
    - AI Agent : The business could automate bookings, FAQs, or lead capture (e.g., they have a site, good traffic, but manual booking processes).

    Instructions:
    1. Evaluate the lead data provided.
    2. Assign exactly ONE of the service categories above that is most appropriate.
    3. Generate a "score" from 1-100 representing how strong of a lead this is (higher is better). For instance, missing website = strong lead for Full-Stack. Slow site with many reviews = strong lead for Redesign. High reviews + no chat = strong lead for AI Chatbot.
    4. Write a 1-line personalized "pitch" hook that mentions a specific data point (like review count, missing chat, slow site) and proposes a solution.

    Output format MUST be valid JSON:
    {
      "service_tag": "string (one of the 4 categories, or 'None')",
      "score": int,
      "pitch": "string (1-line hook)"
    }
    """
    
    user_prompt = f"Lead Data:\n{json.dumps(lead_data, indent=2)}"
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini", # Using cost-effective model
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            response_format={"type": "json_object"}
        )
        
        result_content = response.choices[0].message.content
        result_json = json.loads(result_content)
        
        return {
            "service_tag": result_json.get("service_tag", "None"),
            "score": result_json.get("score", 0),
            "pitch": result_json.get("pitch", "")
        }
        
    except Exception as e:
        print(f"OpenAI API Error: {e}")
        return {
            "service_tag": "Error",
            "score": 0,
            "pitch": str(e)
        }
