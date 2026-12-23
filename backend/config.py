"""All settings of the backend are kept in this one file."""

import os

from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
APP_SECRET = os.getenv("APP_SECRET", "")

CHAT_MODEL = os.getenv("CHAT_MODEL", "gemini-3.5-flash-lite")
EMBED_MODEL = os.getenv("EMBED_MODEL", "gemini-embedding-2")
EMBED_DIM = 768

MAX_FILE_MB = 10
MAX_PAGES = 80
MAX_CHUNKS = 600
MAX_SESSIONS = 20

CHUNK_SIZE = 1200
CHUNK_OVERLAP = 200
TOP_K = 5
MAX_CONTEXT_CHARS = 40000