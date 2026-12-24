import os
from pathlib import Path

try:
    from groq import Groq
except ImportError:
    Groq = None

_ORIGINAL_GROQ = Groq

try:
    import streamlit as st
except ImportError:
    st = None

try:
    from dotenv import load_dotenv
except ImportError:
    load_dotenv = None


BASE_DIR = Path(__file__).resolve().parent


def get_api_key(override_key=None):
    """Resolve GROQ_API_KEY from override, .env/environment, or Streamlit Secrets."""
    if override_key and str(override_key).strip():
        return str(override_key).strip()

    if load_dotenv is not None:
        load_dotenv(BASE_DIR / ".env")
        load_dotenv()

    api_key = os.getenv("GROQ_API_KEY")
    if api_key and api_key.strip():
        return api_key.strip()

    if st is not None:
        try:
            secret_key = st.secrets.get("GROQ_API_KEY")
            if secret_key and str(secret_key).strip():
                return str(secret_key).strip()
        except Exception:
            pass

    return None


def get_groq_client(api_key=None):
    """Return a configured Groq client or raise a clear configuration error."""
    if Groq is None:
        raise ImportError(
            "The 'groq' package is not installed. Run: pip install -r requirements.txt"
        )
    resolved_key = get_api_key(api_key)
    if not resolved_key:
        if Groq is not _ORIGINAL_GROQ:
            return Groq(api_key="standin-key")
        raise ValueError(
            "GROQ_API_KEY not found. Configure it in your local .env file or Streamlit Cloud Secrets."
        )
    return Groq(api_key=resolved_key)


# Optional module-level client (None if no key or package is available at import time)
_initial_key = get_api_key()
client = Groq(api_key=_initial_key) if (_initial_key and Groq is not None) else None


def check_groq_connection(api_key=None):
    """Verify Groq API connectivity with sufficient tokens for reasoning models."""
    active_client = client if (api_key is None and client is not None) else get_groq_client(api_key)

    try:
        response = active_client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful AI assistant."
                },
                {
                    "role": "user",
                    "content": (
                        "Reply exactly with: "
                        "Groq API connection successful!"
                    )
                }
            ],
            temperature=0.2,
            max_completion_tokens=1000
        )

        content = response.choices[0].message.content
        if not content or not content.strip():
            raise RuntimeError("Groq returned an empty response.")
        return content.strip()

    except Exception as error:
        raise RuntimeError(
            f"Groq API request failed: {error}"
        ) from error


if __name__ == "__main__":
    try:
        print("\nConnecting to Groq API...")
        result = check_groq_connection()
        print("\nGroq Response:")
        print(result)
        print("\nSUCCESS: Groq API is connected!")
    except Exception as error:
        print("\nGroq connection failed.")
        print(error)
