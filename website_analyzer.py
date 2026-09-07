import os
import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()

def analyze_pagespeed(url):
    """
    Calls Google PageSpeed Insights API to get mobile performance score.
    Returns score from 0 to 100.
    """
    api_key = os.getenv("GOOGLE_PAGESPEED_API_KEY")
    if not api_key:
        return None
        
    api_url = f"https://www.googleapis.com/pagespeedonline/v5/runPagespeed"
    params = {
        "url": url,
        "key": api_key,
        "strategy": "mobile"
    }
    
    try:
        response = requests.get(api_url, params=params, timeout=30)
        if response.status_code == 200:
            data = response.json()
            score = data.get("lighthouseResult", {}).get("categories", {}).get("performance", {}).get("score")
            if score is not None:
                return score * 100 # convert 0-1 to 0-100
    except Exception as e:
        print(f"PageSpeed API error for {url}: {e}")
        
    return None

def analyze_website_content(url):
    """
    Fetches the website HTML and looks for signatures of chat, booking, or e-commerce.
    """
    features = {
        "mobile_friendly": True, # Hard to accurately detect without headless browser, but PageSpeed score implies it. We will leave as True or None.
        "has_chat": False,
        "has_booking": False,
        "has_ecommerce": False
    }
    
    try:
        # Add a user-agent to avoid simple blocks
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
        response = requests.get(url, headers=headers, timeout=15)
        
        if response.status_code != 200:
            return features
            
        html_content = response.text.lower()
        
        # Check for chat widgets
        chat_signatures = ['intercom', 'drift', 'crisp', 'tidio', 'tawk.to', 'zendesk', 'livechat']
        if any(sig in html_content for sig in chat_signatures):
            features['has_chat'] = True
            
        # Check for booking links/widgets
        booking_signatures = ['calendly', 'acuityscheduling', 'vagaro', 'mindbody', 'setmore', 'simplybook', 'book online']
        if any(sig in html_content for sig in booking_signatures):
            features['has_booking'] = True
            
        # Check for e-commerce
        ecommerce_signatures = ['shopify', 'woocommerce', 'bigcommerce', 'magento', 'add to cart', 'checkout']
        if any(sig in html_content for sig in ecommerce_signatures):
            features['has_ecommerce'] = True
            
    except Exception as e:
        print(f"Error fetching website {url}: {e}")
        
    return features

def analyze_website(url):
    """
    Combine PageSpeed score and content analysis.
    """
    if not url:
        return {
            "load_speed": None,
            "has_chat": False,
            "has_booking": False,
            "has_ecommerce": False
        }
        
    # Standardize URL
    if not url.startswith("http"):
        url = "https://" + url
        
    speed_score = analyze_pagespeed(url)
    content_features = analyze_website_content(url)
    
    return {
        "load_speed": speed_score,
        "has_chat": content_features["has_chat"],
        "has_booking": content_features["has_booking"],
        "has_ecommerce": content_features["has_ecommerce"]
    }
