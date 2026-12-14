"""Pick the LLM provider from whichever key is configured.

Gemini (free key from Google AI Studio, does not expire) is preferred; AI Pipe is
still supported. Both are called through the OpenAI-compatible chat API.
"""
import os


def _secret(name: str) -> str | None:
    value = os.getenv(name)
    if value:
        return value
    try:  # Streamlit Cloud secrets, when not exported as environment variables
        import streamlit as st
        return st.secrets.get(name)
    except Exception:
        return None


def llm_settings() -> dict | None:
    gemini_key = _secret("GEMINI_API_KEY")
    if gemini_key:
        return {
            "api_key": gemini_key,
            "base_url": _secret("LLM_BASE_URL") or "https://generativelanguage.googleapis.com/v1beta/openai/",
            "model": _secret("LLM_MODEL") or "gemini-3.5-flash-lite",
        }
    pipe_key = _secret("AI_PIPE_KEY")
    if pipe_key:
        return {
            "api_key": pipe_key,
            "base_url": _secret("LLM_BASE_URL") or "https://aipipe.org/openai/v1",
            "model": _secret("LLM_MODEL") or "gpt-4o-mini",
        }
    return None


MISSING_KEY_MESSAGE = (
    "No LLM API key is configured. Add GEMINI_API_KEY (free from Google AI Studio) "
    "to the app's Secrets on Streamlit Cloud, or to a `.env` file locally."
)
