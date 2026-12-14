# AI Agent Service — Gemini + OpenAI Compatible

import os
from typing import Optional
import httpx

class AIService:
    def __init__(self):
        self.api_key = os.getenv("LLM_API_KEY", "")
        self.base_url = os.getenv("LLM_BASE_URL", "https://generativelanguage.googleapis.com/v1beta")
        self.model = os.getenv("LLM_MODEL", "gemini-1.5-flash")
        self.enabled = bool(self.api_key and self.api_key != "your-api-key-here")
        self.is_gemini = "generativelanguage" in self.base_url or "gemini" in self.model.lower()

    async def _call_llm(self, prompt: str) -> Optional[str]:
        """Call LLM API (Gemini or OpenAI compatible)"""
        if not self.enabled:
            return None

        try:
            async with httpx.AsyncClient() as client:
                if self.is_gemini:
                    # Gemini API format
                    url = f"{self.base_url}/models/{self.model}:generateContent?key={self.api_key}"
                    response = await client.post(
                        url,
                        json={"contents": [{"parts": [{"text": prompt}]}]},
                        timeout=30.0
                    )
                    data = response.json()
                    return data["candidates"][0]["content"]["parts"][0]["text"].strip()
                else:
                    # OpenAI compatible
                    response = await client.post(
                        f"{self.base_url}/chat/completions",
                        headers={"Authorization": f"Bearer {self.api_key}"},
                        json={
                            "model": self.model,
                            "messages": [{"role": "user", "content": prompt}],
                            "temperature": 0.7,
                            "max_tokens": 300
                        },
                        timeout=30.0
                    )
                    data = response.json()
                    return data["choices"][0]["message"]["content"].strip()
        except Exception as e:
            print(f"[AI ERROR] {e}")
            return None

    def generate_research_summary(self, company: str, contact_name: str, title: Optional[str] = None) -> str:
        # Fallback template (async call would be needed for real LLM)
        return f"{company} is actively developing projects in the real estate sector. {contact_name} is a key stakeholder who would benefit from professional architectural visualization to support marketing and sales efforts."

    def generate_personalized_email(self, company: str, contact_name: str, research_summary: str) -> str:
        return f"""Hi {contact_name},

I noticed {company}'s recent activity in real estate development.

At Pixarch, we create high-quality architectural visualizations (renders, walkthroughs, and marketing materials) that help teams present projects more effectively.

{research_summary}

Would you be open to a brief call this week to explore a potential collaboration?

Best regards,
Pixarch Team"""

ai_service = AIService()
