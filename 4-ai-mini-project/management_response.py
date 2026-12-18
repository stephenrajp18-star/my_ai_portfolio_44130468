from pathlib import Path

import groq_client
from groq_client import get_groq_client
from complaint_extractor import MODEL_NAME


# ==========================================
# 1. CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

PROMPT_FILE = (
    BASE_DIR / "prompts" / "management_response.txt"
)

# Kept for backward compatibility with tests or scripts that patch `client`.
client = groq_client.client


# ==========================================
# 2. LOAD MANAGEMENT PROMPT
# ==========================================

def build_management_prompt(
    review_text,
    complaint,
    department,
    severity
):
    if not PROMPT_FILE.exists():
        raise FileNotFoundError(
            f"Prompt file not found: {PROMPT_FILE}"
        )

    template = PROMPT_FILE.read_text(encoding="utf-8")

    replacements = {
        "{{REVIEW_TEXT}}": review_text,
        "{{COMPLAINT}}": complaint,
        "{{DEPARTMENT}}": department,
        "{{SEVERITY}}": severity
    }

    for placeholder, value in replacements.items():
        template = template.replace(
            placeholder,
            str(value)
        )

    return template


# ==========================================
# 3. GENERATE MANAGEMENT RESPONSE
# ==========================================

def generate_management_response(
    review_text,
    complaint,
    department,
    severity,
    api_key=None
):
    if not isinstance(review_text, str) or not review_text.strip():
        raise ValueError("Review text cannot be empty.")

    if not isinstance(complaint, str) or not complaint.strip():
        raise ValueError("Complaint cannot be empty.")

    if department not in [
        "Housekeeping",
        "Front Desk",
        "Food",
        "Maintenance",
        "Billing"
    ]:
        raise ValueError("Invalid department.")

    if severity not in [
        "Low",
        "Medium",
        "High",
        "Critical"
    ]:
        raise ValueError("Invalid severity.")

    prompt = build_management_prompt(
        review_text,
        complaint,
        department,
        severity
    )

    active_client = client if (api_key is None and client is not None) else get_groq_client(api_key)

    response = active_client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an experienced hotel customer "
                    "support manager. Write empathetic, "
                    "professional and specific responses."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.4,
        # Sufficient budget so reasoning models emit full final content.
        max_completion_tokens=1500
    )

    result = response.choices[0].message.content

    if not result or not result.strip():
        raise ValueError(
            "Groq returned an empty management response."
        )

    return result.strip()
