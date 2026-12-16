# 2. AI Coding — Code Written by AI, Bug Found & Fixed

This folder documents an AI-generated Python helper used during development of the **HotelIQ** prompt-building pipeline, including **one real bug found**, **the fix**, and **how I found it**.

---

## Files
- [`buggy_prompt_builder.py`](./buggy_prompt_builder.py) — Original AI-generated code containing the double-quoting bug.
- [`fixed_prompt_builder.py`](./fixed_prompt_builder.py) — Fixed code with clean JSON escaping and valid prompt output.

---

## 1. The AI-Written Code
I asked an AI assistant to write a Python `build_prompt(template, review_id, review_text)` function that safely injects `review_id` and `review_text` into our JSON-schema prompt template (`complaint_extraction.txt`), where the template contains:

```json
{
  "review_id": "{{REVIEW_ID}}",
  "complaints": []
}
```

The AI wrote:

```python
prompt = template.replace(
    "{{REVIEW_ID}}",
    json.dumps(str(review_id), ensure_ascii=False),
)
prompt = prompt.replace(
    "{{REVIEW_TEXT}}",
    json.dumps(review_text, ensure_ascii=False),
)
```

---

## 2. The Bug Found
`json.dumps("REV001")` returns `'"REV001"'` (a string **already wrapped in double quotes**).  
Because the template **already had quotes** around `"{{REVIEW_ID}}"`, replacing `{{REVIEW_ID}}` with `json.dumps(...)` produced **invalid double-quoted JSON** inside the prompt:

```json
{
  "review_id": ""REV001"",
  "complaints": []
}
```

---

## 3. How I Found It
1. I printed the rendered prompt string to the terminal while debugging `HotelIQ`'s complaint extractor (`complaint_extractor.py`).
2. I noticed `"review_id": ""REV001""` in the JSON example block at the bottom of the prompt.
3. Passing that snippet to `json.loads()` confirmed it raised a `json.JSONDecodeError`.

---

## 4. The Fix
Either replace the entire quoted placeholder `"{{REVIEW_ID}}"` or strip/escape only the inner value when the template already supplies outer quotes:

```python
escaped_review_id = json.dumps(str(review_id), ensure_ascii=False)[1:-1]
prompt = template.replace("{{REVIEW_ID}}", escaped_review_id)
```

Using `json.dumps(...)[1:-1]` preserves JSON-safe escaping (for quotes, backslashes, and newlines) **without** adding duplicate outer quotation marks.

### Verification Output
Running both scripts (`python3 buggy_prompt_builder.py` and `python3 fixed_prompt_builder.py`):
- `buggy_prompt_builder.py` -> produces `"review_id": ""REV001""` (invalid JSON: `JSONDecodeError`).
- `fixed_prompt_builder.py` -> produces `"review_id": "REV001"` (valid JSON parsed cleanly).
