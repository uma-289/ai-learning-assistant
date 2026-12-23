"""All calls from the frontend to the backend are written here."""

import os

import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()


def setting(name: str, default: str = "") -> str:
    """Reads Streamlit secrets first (cloud), then .env (your laptop)."""
    try:
        return st.secrets[name]
    except Exception:
        return os.getenv(name, default)


BACKEND_URL = setting(
    "BACKEND_URL",
    "http://127.0.0.1:8000"
).rstrip("/")


def call(method: str, path: str, session_id: str, **kwargs) -> dict:
    headers = {
        "X-Session-Id": session_id,
        "X-App-Secret": setting("APP_SECRET"),
    }

    try:
        response = requests.request(
            method,
            BACKEND_URL + path,
            headers=headers,
            timeout=600,
            **kwargs
        )
    except requests.RequestException:
        raise RuntimeError(
            "Cannot reach the server. If it was sleeping, wait 1 minute."
        )

    try:
        body = response.json()
    except ValueError:
        raise RuntimeError(
            f"Server is not ready ({response.status_code})."
        )

    if not response.ok:
        raise RuntimeError(
            str(body.get("detail", "Request failed."))
        )

    return body