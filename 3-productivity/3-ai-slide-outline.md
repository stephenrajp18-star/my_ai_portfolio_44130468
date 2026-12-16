# Productivity Sample 3: AI-Made Slide Outline

## Prompt Used
> Create an 8-slide presentation outline for demonstrating "HotelIQ – AI-Powered Hotel Review Intelligence" to trainers and stakeholders. Cover the problem, architecture, live demo, testing, and responsible AI.

---

## AI-Generated Slide Outline

### Slide 1: Title Slide
- **Title:** HotelIQ – AI-Powered Hotel Review Intelligence
- **Subtitle:** Transforming Unstructured Guest Reviews into Actionable Insights
- **Presenter:** Stephen Raj.P | Live App: `https://hoteliq-review-analyzer.streamlit.app/`

### Slide 2: Problem Statement
- Hotels receive high volumes of text reviews across multiple branches.
- Manual reading is slow, inconsistent, and delays action on urgent complaints.
- **Goal:** Automate complaint extraction, department routing, severity scoring, and response drafting.

### Slide 3: Solution & System Architecture
- **Tech Stack:** Python, Streamlit, Pandas, Groq API (`openai/gpt-oss-120b`).
- **Pipeline:** CSV Upload -> Pandas Validation -> AI Complaint Extraction (JSON) -> Evidence Verification -> Management Response -> Dashboard & CSV Export.

### Slide 4: Prompt Design & Guardrails
- Strict 5-department taxonomy (`Housekeeping`, `Front Desk`, `Food`, `Maintenance`, `Billing`).
- False-positive prevention (ignores neutral observations and neighbourhood comments).
- Exact-quote evidence requirement for transparency.

### Slide 5: Working Demo Walkthrough
- Uploading `hotel_reviews_ai22_dataset.csv` in Streamlit.
- Exploring branch ratings, monthly trends, extracted complaints, and generating a 50–90 word management reply.

### Slide 6: Dataset & Key Results
- **100 reviews** across **42 branches**, average rating **3.84 / 5**.
- **73 complaints extracted:** Maintenance (55), Front Desk (11), Food (4), Housekeeping (3), Billing (0).

### Slide 7: Testing, Iteration & API Limitations
- 10 functional test cases (`TEST001`–`TEST010`) covering positive, multi-complaint, billing, and false-positive edge cases.
- Prompt refinement reduced false positives and duplicate extractions.
- Handled Groq HTTP 429 daily token limits gracefully.

### Slide 8: Responsible AI & Future Scope
- API keys stored in `.env` / `st.secrets` (never committed).
- Human-in-the-loop review before sending management responses; no invented refunds or legal liability.
- **Future:** Multilingual support, real-time API ingestion, database storage, and automated department alerts.

---

## What I Verified
- Verified that the model name (`openai/gpt-oss-120b`), library stack (Python, Streamlit, Pandas, Groq), and 5 departments match the actual implementation in `4-ai-mini-project/`.
- Confirmed the live URL (`https://hoteliq-review-analyzer.streamlit.app/`) and dataset metrics match `README.md` and `TESTING_REPORT.md`.
- Checked that slide 7 honestly notes the Groq HTTP 429 rate-limit observation documented in `TESTING_REPORT.md`.
