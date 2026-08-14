import random
import requests
from typing import Dict, Any, List
from app.config import settings

class GooglePlacesClient:
    def __init__(self):
        self.api_key = settings.GOOGLE_MAPS_API_KEY
        self.base_url = "https://maps.googleapis.com/maps/api/place"

    def search_businesses(self, query: str, location: str, radius: int = 50000, max_results: int = 20) -> List[Dict[str, Any]]:
        if not self.api_key:
            raise ValueError("Google Maps API key is not configured.")

        endpoint = f"{self.base_url}/textsearch/json"
        search_query = f"{query} in {location}"
        
        params = {
            "query": search_query,
            "key": self.api_key,
            "radius": radius
        }

        try:
            response = requests.get(endpoint, params=params, timeout=20)
            response.raise_for_status()

            data = response.json()
            if data.get("status") not in (None, "OK", "ZERO_RESULTS"):
                error_message = data.get("error_message") or data.get("status")
                raise RuntimeError(f"Google Places API error: {error_message}")
            results = data.get("results", [])
        except Exception as e:
            print(f"Google Places API unavailable ({e}). Falling back to demo data.")
            return self._demo_businesses(query, location, max_results)

        businesses = []
        for result in results[:max_results]:
            business = {
                "place_id": result.get("place_id"),
                "name": result.get("name"),
                "address": result.get("formatted_address"),
                "rating": result.get("rating"),
                "review_count": result.get("user_ratings_total"),
                "latitude": result.get("geometry", {}).get("location", {}).get("lat"),
                "longitude": result.get("geometry", {}).get("location", {}).get("lng"),
            }
            businesses.append(business)
            
        return businesses

    def get_place_details(self, place_id: str) -> Dict[str, Any]:
        if place_id.startswith("demo_"):
            return self._demo_details(place_id)

        if not self.api_key:
            raise ValueError("Google Maps API key is not configured.")

        endpoint = f"{self.base_url}/details/json"
        params = {
            "place_id": place_id,
            "fields": "name,formatted_address,geometry,formatted_phone_number,website,rating,user_ratings_total",
            "key": self.api_key
        }

        try:
            response = requests.get(endpoint, params=params, timeout=20)
            response.raise_for_status()

            data = response.json()
            result = data.get("result", {})
        except Exception as e:
            print(f"Google Places details API unavailable ({e}). Using demo details.")
            return self._demo_details(place_id)

        return {
            "name": result.get("name"),
            "address": result.get("formatted_address"),
            "phone": result.get("formatted_phone_number"),
            "website": result.get("website"),
            "rating": result.get("rating"),
            "review_count": result.get("user_ratings_total"),
            "latitude": result.get("geometry", {}).get("location", {}).get("lat"),
            "longitude": result.get("geometry", {}).get("location", {}).get("lng"),
        }

    def _demo_businesses(self, query: str, location: str, max_results: int) -> List[Dict[str, Any]]:
        keywords = [w for w in query.replace(",", " ").split() if len(w) > 2] or ["Business"]
        city = (location or "Local").split(",")[0].strip() or "Local"
        adjectives = ["Premier", "Elite", "Summit", "Lakeside", "Crest", "Harbor", "Maple", "Golden", "Oakwood", "Pinnacle", "Brightstar", "Unity"]

        businesses = []
        for i in range(min(max_results, 12)):
            adj = adjectives[i % len(adjectives)]
            kw = keywords[i % len(keywords)].capitalize()
            businesses.append({
                "place_id": f"demo_{i}_{abs(hash(f'{query}{location}{i}'))}",
                "name": f"{adj} {kw} {city}",
                "address": f"{100 + i * 17} Main St, {city}",
                "rating": round(3.6 + (i % 5) * 0.2, 1),
                "review_count": (i + 3) * 8,
                "latitude": 29.76 + i * 0.015,
                "longitude": -95.36 + i * 0.012,
            })
        return businesses

    def _demo_details(self, place_id: str) -> Dict[str, Any]:
        seed = abs(hash(place_id))
        random.seed(seed)
        return {
            "name": "Demo Business",
            "address": "Main St",
            "phone": f"(555) 0{seed % 900 + 100}-{1000 + seed % 9000}",
            "website": "",
            "rating": round(3.6 + (seed % 5) * 0.2, 1),
            "review_count": (seed % 20 + 3) * 8,
            "latitude": 29.76,
            "longitude": -95.36,
        }
