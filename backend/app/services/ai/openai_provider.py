import json
from typing import Dict, Any, List
from openai import OpenAI
from .provider import AIProvider

class OpenAIProvider(AIProvider):
    def __init__(self, api_key: str):
        self.client = OpenAI(api_key=api_key)
        self.model = "gpt-4o-mini"

    def _call_llm(self, system_prompt: str, user_prompt: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            response_format={"type": "json_object"}
        )
        return response.choices[0].message.content

    def analyze_website(self, content: str) -> Dict[str, Any]:
        system_prompt = "You are an AI assistant that analyzes website content for a lead generation tool. Return your analysis in valid JSON format with a key 'findings' containing a list of objects with 'finding', 'evidence', and 'confidence' (int 0-100)."
        user_prompt = f"Analyze this website content and identify any issues or signals about the business:\n\n{content}"
        result = self._call_llm(system_prompt, user_prompt)
        return json.loads(result)

    def detect_opportunities(self, website_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        system_prompt = "You detect service opportunities. Return valid JSON with key 'opportunities' containing a list of objects with 'service', 'priority' (HIGH/MEDIUM/LOW), 'reason', and 'confidence' (int 0-100)."
        user_prompt = f"Based on this website data, what DevVerse AI or Automation services are good fits?\n\n{json.dumps(website_data)}"
        result = self._call_llm(system_prompt, user_prompt)
        return json.loads(result).get("opportunities", [])

    def generate_outreach(self, lead_data: Dict[str, Any], service: str, method: str) -> str:
        system_prompt = "You are a professional B2B copywriter. Return valid JSON with a single key 'message'."
        user_prompt = f"Generate a short, consultative {method} outreach message offering {service} to this business: {json.dumps(lead_data)}. Do not invent facts."
        result = self._call_llm(system_prompt, user_prompt)
        return json.loads(result).get("message", "")

    def generate_call_script(self, lead_data: Dict[str, Any], service: str) -> str:
        system_prompt = "You are a professional B2B salesperson. Return valid JSON with a single key 'script'."
        user_prompt = f"Generate a natural, non-aggressive cold call script offering {service} to this business: {json.dumps(lead_data)}. Do not invent facts."
        result = self._call_llm(system_prompt, user_prompt)
        return json.loads(result).get("script", "")

    def generate_followup(self, lead_data: Dict[str, Any], history: str) -> str:
        system_prompt = "You are a professional B2B salesperson. Return valid JSON with a single key 'message'."
        user_prompt = f"Generate a short follow-up message for this business: {json.dumps(lead_data)}. Previous history: {history}."
        result = self._call_llm(system_prompt, user_prompt)
        return json.loads(result).get("message", "")
