"""Fixed prompt builder (preserves JSON escaping without duplicate quotes)."""

import json

TEMPLATE = """Analyze the review and return valid JSON:
REVIEW_TEXT: {{REVIEW_TEXT}}

{
  "review_id": "{{REVIEW_ID}}",
  "complaints": []
}"""


def build_prompt_fixed(template: str, review_id: str, review_text: str) -> str:
    # Strip outer quotes from json.dumps because the template already wraps "{{REVIEW_ID}}"
    escaped_review_id = json.dumps(str(review_id), ensure_ascii=False)[1:-1]
    prompt = template.replace("{{REVIEW_ID}}", escaped_review_id)
    prompt = prompt.replace(
        "{{REVIEW_TEXT}}",
        json.dumps(review_text, ensure_ascii=False),
    )
    return prompt


if __name__ == "__main__":
    rendered = build_prompt_fixed(
        TEMPLATE,
        "REV001",
        "The AC was not working.",
    )
    print("Rendered prompt:\n")
    print(rendered)

    json_block = rendered.split("\n\n", 1)[1]
    parsed = json.loads(json_block)
    print("\nJSON check: VALID ->", parsed)
