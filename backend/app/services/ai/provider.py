from abc import ABC, abstractmethod
from typing import Dict, Any, List

class AIProvider(ABC):
    @abstractmethod
    def analyze_website(self, content: str) -> Dict[str, Any]:
        """Analyzes website content to find issues and opportunities."""
        pass
        
    @abstractmethod
    def detect_opportunities(self, website_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Detects service opportunities based on website analysis."""
        pass

    @abstractmethod
    def generate_outreach(self, lead_data: Dict[str, Any], service: str, method: str) -> str:
        """Generates an outreach message for the lead."""
        pass
        
    @abstractmethod
    def generate_call_script(self, lead_data: Dict[str, Any], service: str) -> str:
        """Generates a call script for the lead."""
        pass
        
    @abstractmethod
    def generate_followup(self, lead_data: Dict[str, Any], history: str) -> str:
        """Generates a follow-up message."""
        pass
