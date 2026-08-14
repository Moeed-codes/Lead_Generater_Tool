from app.config import settings
from .provider import AIProvider

def get_ai_provider() -> AIProvider:
    # We will import these locally to avoid circular imports if needed later, 
    # but for now we can import them here if they exist.
    from .openai_provider import OpenAIProvider
    from .gemini_provider import GeminiProvider
    
    if settings.OPENAI_API_KEY:
        return OpenAIProvider(settings.OPENAI_API_KEY)
    elif settings.GEMINI_API_KEY:
        return GeminiProvider(settings.GEMINI_API_KEY)
    else:
        raise ValueError("No AI provider configured. Set OPENAI_API_KEY or GEMINI_API_KEY in .env")
