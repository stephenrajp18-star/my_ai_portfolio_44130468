
import json
from pathlib import Path

from groq_client import client


# ==========================================
# 1. CONFIGURATION
# ==========================================

MODEL_NAME = "openai/gpt-oss-120b"

BASE_DIR = Path(__file__).resolve().parent
PROMPT_FILE = BASE_DIR / "prompts" / "complaint_extraction.txt"

VALID_DEPARTMENTS = [
    "Housekeeping",
    "Front Desk",
    "Food",
    "Maintenance",
    "Billing"
]

VALID_SEVERITIES = [
    "Low",
    "Medium",
    "High",
    "Critical"
]


# ==========================================
# 2. LOAD EXTRACTION PROMPT
# ==========================================

def build_prompt(review_id, review_text):

    if not PROMPT_FILE.exists():
        raise FileNotFoundError(
            f"Prompt file not found: {PROMPT_FILE}"
        )

    template = PROMPT_FILE.read_text(encoding="utf-8")

    prompt = template.replace(
        "{{REVIEW_ID}}",
        json.dumps(str(review_id), ensure_ascii=False)
    )

    prompt = prompt.replace(
        "{{REVIEW_TEXT}}",
        json.dumps(review_text, ensure_ascii=False)
    )

    return prompt


# ==========================================
# 3. AI COMPLAINT EXTRACTION
# ==========================================

def extract_complaints(review_id, review_text):

    if not isinstance(review_text, str) or not review_text.strip():
        raise ValueError("Review text cannot be empty.")

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a conservative hotel complaint "
                    "extraction engine. Extract only clearly "
                    "expressed hotel-related complaints. "
                    "Avoid false positives. Use only the five "
                    "permitted departments. Return valid JSON only."
                )
            },
            {
                "role": "user",
                "content": build_prompt(review_id, review_text)
            }
        ],
        temperature=0.1,
        max_completion_tokens=2000,
        response_format={"type": "json_object"}
    )

    result = response.choices[0].message.content

    if not result:
        raise ValueError("Groq returned an empty response.")

    # ==========================================
    # 4. JSON VALIDATION
    # ==========================================

    try:
        data = json.loads(result)
    except json.JSONDecodeError as error:
        raise ValueError(
            "Groq returned invalid JSON."
        ) from error

    if not isinstance(data, dict):
        raise ValueError("AI response must be a JSON object.")

    if data.get("review_id") != str(review_id):
        raise ValueError("AI returned an incorrect review ID.")

    complaints = data.get("complaints")

    if not isinstance(complaints, list):
        raise ValueError("Complaints must be a JSON list.")

    # ==========================================
    # 5. COMPLAINT FIELD VALIDATION
    # ==========================================

    validated_complaints = []
    seen_evidence = set()

    for complaint in complaints:

        if not isinstance(complaint, dict):
            continue

        description = complaint.get("complaint")
        department = complaint.get("department")
        severity = complaint.get("severity")
        evidence = complaint.get("evidence")

        if not isinstance(description, str) or not description.strip():
            continue

        if department not in VALID_DEPARTMENTS:
            continue

        if severity not in VALID_SEVERITIES:
            continue

        if not isinstance(evidence, str) or not evidence.strip():
            continue

        # Evidence must occur in the original review.
        if evidence.casefold() not in review_text.casefold():
            continue

        # Prevent duplicate evidence phrases.
        evidence_key = evidence.strip().casefold()

        if evidence_key in seen_evidence:
            continue

        seen_evidence.add(evidence_key)

        validated_complaints.append({
            "complaint": description.strip(),
            "department": department,
            "severity": severity,
            "evidence": evidence.strip()
        })

    # ==========================================
    # 6. FINAL STRUCTURED OUTPUT
    # ==========================================

    return {
        "review_id": str(review_id),
        "complaints": validated_complaints
    }
