import json
import google.generativeai as genai
from typing import Dict, Any, List
from .provider import AIProvider

class GeminiProvider(AIProvider):
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')

    def _call_llm(self, system_prompt: str, user_prompt: str) -> str:
        prompt = f"SYSTEM INSTRUCTION:\n{system_prompt}\n\nUSER PROMPT:\n{user_prompt}\n\nReturn strictly valid JSON without markdown blocks."
        response = self.model.generate_content(prompt)
        text = response.text.strip()
        if text.startswith("```json"):
            text = text[7:]
        if text.endswith("```"):
            text = text[:-3]
        return text.strip()

    def analyze_website(self, content: str) -> Dict[str, Any]:
        system_prompt = "You are an AI assistant that analyzes website content for a lead generation tool. Return your analysis in valid JSON format with a key 'findings' containing a list of objects with 'finding', 'evidence', and 'confidence' (int 0-100)."
        user_prompt = f"Analyze this website content and identify any issues or signals about the business:\n\n{content}"
        result = self._call_llm(system_prompt, user_prompt)
        try:
            return json.loads(result)
        except:
            return {"findings": []}

    def detect_opportunities(self, website_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        system_prompt = "You detect service opportunities. Return valid JSON with key 'opportunities' containing a list of objects with 'service', 'priority' (HIGH/MEDIUM/LOW), 'reason', and 'confidence' (int 0-100)."
        user_prompt = f"Based on this website data, what DevVerse AI or Automation services are good fits?\n\n{json.dumps(website_data)}"
        result = self._call_llm(system_prompt, user_prompt)
        try:
            return json.loads(result).get("opportunities", [])
        except:
            return []

    def generate_outreach(self, lead_data: Dict[str, Any], service: str, method: str) -> str:
        system_prompt = "You are a professional B2B copywriter. Return valid JSON with a single key 'message'."
        user_prompt = f"Generate a short, consultative {method} outreach message offering {service} to this business: {json.dumps(lead_data)}. Do not invent facts."
        result = self._call_llm(system_prompt, user_prompt)
        try:
            return json.loads(result).get("message", "")
        except:
            return ""

    def generate_call_script(self, lead_data: Dict[str, Any], service: str) -> str:
        system_prompt = "You are a professional B2B salesperson. Return valid JSON with a single key 'script'."
        user_prompt = f"Generate a natural, non-aggressive cold call script offering {service} to this business: {json.dumps(lead_data)}. Do not invent facts."
        result = self._call_llm(system_prompt, user_prompt)
        try:
            return json.loads(result).get("script", "")
        except:
            return ""

    def generate_followup(self, lead_data: Dict[str, Any], history: str) -> str:
        system_prompt = "You are a professional B2B salesperson. Return valid JSON with a single key 'message'."
        user_prompt = f"Generate a short follow-up message for this business: {json.dumps(lead_data)}. Previous history: {history}."
        result = self._call_llm(system_prompt, user_prompt)
        try:
            return json.loads(result).get("message", "")
        except:
            return ""
