import os
from dotenv import load_dotenv

from app.services.llm.groq_service import GroqService

load_dotenv()

_llm = None


def get_llm():
    global _llm

    if _llm is None:

        provider = os.getenv("LLM_PROVIDER", "").strip().lower()

        print(f"Provider = '{provider}'")

        if provider == "groq":
            _llm = GroqService()
        else:
            raise ValueError(
                f"Unsupported LLM provider: '{provider}'"
            )

    return _llm