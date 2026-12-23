"""Sends a prompt to the Gemini chat model and returns the answer text."""

from google.genai import types

from backend import config
from backend.errors import AppError
from backend.gemini_client import call_with_retry, get_client


def generate(prompt: str, system: str) -> str:
    client = get_client()

    response = call_with_retry(
        lambda: client.models.generate_content(
            model=config.CHAT_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system
            ),
        )
    )

    if not response.text:
        raise AppError(
            "The AI gave an empty answer. Please try again.",
            502
        )

    return response.text.strip()