import os

from dotenv import load_dotenv
from groq import Groq


load_dotenv()


class AIProvider:
    """Base interface for AI providers."""

    def generate_response(self, message, system_prompt=None, history=None):
        raise NotImplementedError


class GroqProvider(AIProvider):
    """Groq language-model provider."""

    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")
        self.model = os.getenv("GROQ_MODEL")

        if not api_key:
            raise ValueError("GROQ_API_KEY is missing.")

        if not self.model:
            raise ValueError("GROQ_MODEL is missing.")

        self.client = Groq(api_key=api_key)

    def generate_response(self, message, system_prompt=None, history=None):
        messages = []

        if system_prompt:
           messages.append({
               "role": "system",
               "content": system_prompt
           })

        if history:
            for item in history[-20:]:
                if (
                   item.get("role") in ("user", "assistant")
                   and isinstance(item.get("content"), str)
                ):
                   messages.append({
                       "role": item["role"],
                       "content": item["content"]
                   })

        messages.append({
            "role": "user",
            "content": message
        })

        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.7,
            max_completion_tokens=1024
        )

        return response.choices[0].message.content.strip()



class LocalRuleProvider(AIProvider):
    """Fallback placeholder provider."""

    def generate_response(self, message, system_prompt=None, history=None):
        return (
            "Dyto AI's language model is currently unavailable. "
            "Please try again later."
        )



