import os
import requests
from dotenv import load_dotenv

load_dotenv()

def search_places(query, radius_meters=5000):
    """
    Search for places using the Google Places API (New).
    Instead of explicit radius with lat/lng, we rely on the text query containing the location.
    Google Places Text Search API handles "dentists in Austin TX" implicitly.
    """
    api_key = os.getenv("GOOGLE_PLACES_API_KEY")
    if not api_key:
        print("Error: GOOGLE_PLACES_API_KEY not found in environment.")
        return []

    url = "https://places.googleapis.com/v1/places:searchText"
    
    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": api_key,
        "X-Goog-FieldMask": "places.id,places.displayName.text,places.formattedAddress,places.nationalPhoneNumber,places.primaryType,places.rating,places.userRatingCount,places.websiteUri,places.googleMapsUri"
    }
    
    payload = {
        "textQuery": query
    }
    
    response = requests.post(url, headers=headers, json=payload)
    
    if response.status_code != 200:
        print(f"Error from Google Places API: {response.status_code} - {response.text}")
        return []
        
    data = response.json()
    places = data.get("places", [])
    
    results = []
    for place in places:
        # Check if place has displayName object
        display_name = place.get("displayName", {}).get("text", "")
        
        results.append({
            "place_id": place.get("id"),
            "name": display_name,
            "address": place.get("formattedAddress", ""),
            "phone": place.get("nationalPhoneNumber", ""),
            "category": place.get("primaryType", ""),
            "star_rating": place.get("rating", 0.0),
            "review_count": place.get("userRatingCount", 0),
            "website": place.get("websiteUri", ""),
            "maps_link": place.get("googleMapsUri", "")
        })
        
    return results

if __name__ == "__main__":
    # Test
    res = search_places("dentists in Austin TX")
    for r in res[:2]:
        print(r)
