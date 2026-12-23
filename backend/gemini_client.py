"""Creates the Gemini client and handles API errors and retries."""

import logging
import time

from google import genai
from google.genai import errors

from backend import config
from backend.errors import AppError

logger = logging.getLogger(__name__)
_client = None


def get_client() -> genai.Client:
    global _client

    if _client is None:
        if not config.GEMINI_API_KEY:
            raise AppError("GEMINI_API_KEY is missing on the server.", 500)

        _client = genai.Client(api_key=config.GEMINI_API_KEY)

    return _client


def call_with_retry(function, waits=(5, 20, 40)):
    """Runs an API call. If the API is busy, waits and tries again."""

    for attempt in range(len(waits) + 1):
        try:
            return function()

        except errors.APIError as error:
            logger.warning(
                "Gemini error %s: %s",
                error.code,
                error.message
            )

            busy = error.code in (429, 500, 503)

            if busy and attempt < len(waits):
                time.sleep(waits[attempt])
                continue

            if error.code == 429:
                raise AppError(
                    "Free API limit reached. Try again later.",
                    429
                )

            raise AppError(
                f"AI service error ({error.code}).",
                502
            )