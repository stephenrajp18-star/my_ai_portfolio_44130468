# 5. Reflection — Generative AI Module

## 1. What AI Did Well
- **Rapid Prototyping & Boilerplate:** AI accelerated building the Streamlit UI (`app.py`), Pandas validation logic, and structured JSON parsing for `HotelIQ`.
- **Structured Classification & Tone Control:** When given explicit constraints (exact 5-department list, severity definitions, and 50–90 word limits), the Groq `openai/gpt-oss-120b` model consistently produced clean JSON and empathetic management responses.
- **Task Decomposition:** Breaking a large problem into focused steps (dataset schema -> complaint extraction -> response generation -> dashboard) produced far better results than one-shot prompting.

## 2. Where AI Failed
- **Hallucinated Citations:** In my research prompt test (`Hallucination Log.pdf`), an unconstrained prompt asking for 6 IEEE papers led ChatGPT to mix 2 non-IEEE papers into the list.
- **False Positives Without Guardrails:** Early complaint-extraction prompts treated neutral statements (*"The ceiling was low"*) or external surroundings (*"The neighbourhood was dirty"*) as hotel complaints.
- **Subtle Code Bugs:** AI-generated string-replacement code (`json.dumps(review_id)`) double-quoted `"{{REVIEW_ID}}"` inside a JSON template because it did not check the surrounding quotes in the prompt file.
- **Quota / Rate Limits:** During final testing, Groq returned HTTP 429 when the daily token limit was reached, showing that external LLM APIs require retry/error handling.

## 3. What I Learned
- **Constraints Beat Vagueness:** Clear output schemas, negative examples (what *not* to extract), and strict role/policy boundaries dramatically improve reliability.
- **Never Trust AI Arithmetic or Citations Blindly:** All counts, averages, and percentages must be computed deterministically (e.g., with Pandas) and verified against source data.
- **Evidence Grounding:** Requiring the LLM to quote an exact substring from the original review makes it easy to audit whether an extracted complaint is real or hallucinated.
- **Security & Responsible AI:** API keys belong in `.env` or `st.secrets`, never in code, and customer-facing AI responses must always be reviewed by a human.

## 4. What I Will Do Differently Next Time
- **Write Automated Unit & Schema Tests First:** Validate prompt rendering, JSON schemas, and edge cases (`0` complaints, `5+` complaints, rate-limit errors) before running full batch jobs.
- **Track Before-and-After Metrics Systematically:** Log exact pass/fail counts for every prompt change in a versioned test report from day one.
- **Design for Token Efficiency & Caching:** Use compact prompts and cache API responses locally so daily token quotas do not block end-to-end testing.
