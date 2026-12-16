
import os

import streamlit as st
from dotenv import load_dotenv
from groq import Groq


# Load local .env variables
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")


# Load Streamlit Cloud Secrets if local key is unavailable
if not GROQ_API_KEY:
    try:
        GROQ_API_KEY = st.secrets.get("GROQ_API_KEY")
    except Exception:
        GROQ_API_KEY = None


# Validate API key
if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY not found. Configure it in "
        "your local .env file or Streamlit Cloud Secrets."
    )


# Initialize Groq client
client = Groq(api_key=GROQ_API_KEY)


# Test Groq connection
def test_groq_connection():

    try:
        response = client.chat.completions.create(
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
            max_completion_tokens=100
        )

        return response.choices[0].message.content

    except Exception as error:
        raise RuntimeError(
            f"Groq API request failed: {error}"
        ) from error


# Main execution
if __name__ == "__main__":

    try:
        print("\nConnecting to Groq API...")

        result = test_groq_connection()

        print("\nGroq Response:")
        print(result)

        print("\nSUCCESS: Groq API is connected!")

    except Exception as error:
        print("\nGroq connection failed.")
        print(error)
