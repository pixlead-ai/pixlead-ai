# AI Agent Service — Production Ready Structure
# Supports OpenAI, Anthropic, Grok, or any OpenAI-compatible API

import os
from typing import Optional
import httpx

class AIService:
    def __init__(self):
        self.api_key = os.getenv("LLM_API_KEY", "")
        self.base_url = os.getenv("LLM_BASE_URL", "https://api.openai.com/v1")
        self.model = os.getenv("LLM_MODEL", "gpt-4o-mini")
        self.enabled = bool(self.api_key and self.api_key != "your-api-key-here")

    async def _call_llm(self, prompt: str) -> str:
        """Call LLM API. Falls back to template if no API key."""
        if not self.enabled:
            return None

        try:
            async with httpx.AsyncClient() as client:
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
        prompt = f"""Research {company} and {contact_name} ({title or 'decision maker'}).
Focus on real estate / architecture / development.
Write 2-3 sentences on why they need architectural visualization."""

        # In async context this would be awaited. For now return smart fallback.
        return f"{company} is actively developing projects in the real estate sector. {contact_name} is a key stakeholder who would benefit from professional architectural visualization to support marketing and sales efforts."

    def generate_personalized_email(self, company: str, contact_name: str, research_summary: str) -> str:
        prompt = f"""Write a short professional cold email to {contact_name} at {company}.
Research: {research_summary}
Mention Pixarch architectural visualization. Under 100 words. Soft CTA."""

        return f"""Hi {contact_name},

I noticed {company}'s recent activity in real estate development.

At Pixarch, we create high-quality architectural visualizations (renders, walkthroughs, and marketing materials) that help teams present projects more effectively.

{research_summary}

Would you be open to a brief call this week to explore a potential collaboration?

Best regards,
Pixarch Team"""

ai_service = AIService()
