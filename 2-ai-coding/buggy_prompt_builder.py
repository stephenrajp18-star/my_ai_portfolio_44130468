"""AI-written prompt builder (contains double-quoting bug)."""

import json

TEMPLATE = """Analyze the review and return valid JSON:
REVIEW_TEXT: {{REVIEW_TEXT}}

{
  "review_id": "{{REVIEW_ID}}",
  "complaints": []
}"""


def build_prompt_buggy(template: str, review_id: str, review_text: str) -> str:
    prompt = template.replace(
        "{{REVIEW_ID}}",
        json.dumps(str(review_id), ensure_ascii=False),
    )
    prompt = prompt.replace(
        "{{REVIEW_TEXT}}",
        json.dumps(review_text, ensure_ascii=False),
    )
    return prompt


if __name__ == "__main__":
    rendered = build_prompt_buggy(
        TEMPLATE,
        "REV001",
        "The AC was not working.",
    )
    print("Rendered prompt:\n")
    print(rendered)

    json_block = rendered.split("\n\n", 1)[1]
    try:
        json.loads(json_block)
        print("\nJSON check: VALID")
    except json.JSONDecodeError as err:
        print(f"\nJSON check: INVALID ({err})")
