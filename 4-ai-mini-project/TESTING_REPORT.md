
# HotelIQ - Testing Report

## 1. Project Overview

HotelIQ is an AI-powered hotel review intelligence system
built using Python, Streamlit, Pandas and Groq API.

## 2. Dataset Testing

- Total reviews: 100
- Hotel branches: 42
- Required CSV columns validated:
  - review_id
  - hotel_branch
  - stay_month
  - rating
  - review_text

## 3. AI Complaint Extraction

- Model: openai/gpt-oss-120b
- Successful batch extraction: 100 reviews
- Extracted complaints: 73
- Failed reviews during batch extraction: 0

## 4. Functional Test Cases

| Test ID | Scenario | Expected Result |
|---|---|---|
| TEST001 | Positive review | No complaints |
| TEST002 | Dirty bathroom and AC failure | Two complaints |
| TEST003 | Slow food service | Food complaint |
| TEST004 | Slow check-in and unclear communication | Two complaints |
| TEST005 | Duplicate billing and invoice issue | Billing complaint |
| TEST006 | Dirty neighbourhood | No complaints |
| TEST007 | Low ceiling without dissatisfaction | No complaints |
| TEST008 | Unpleasant bathroom smell | Housekeeping complaint |
| TEST009 | Duplicate billing and uncorrected invoice | Billing complaint |
| TEST010 | Hotel Wi-Fi disconnecting | Maintenance complaint |

## 5. Prompt Improvement

The complaint extraction prompt was improved to:

- Reduce false-positive classifications.
- Distinguish neutral observations from complaints.
- Identify genuine hotel-related problems.
- Preserve exact evidence phrases.
- Avoid duplicate complaint extraction.

## 6. API Limitations

During final testing, Groq returned HTTP 429
because the daily token limit was reached.

API-dependent tests must be rerun when quota becomes
available. A rate-limit error is not an extraction failure.

## 7. Dashboard Testing

The following features were implemented and visually tested:

- CSV upload and validation
- Review exploration
- Hotel rating analytics
- Department-wise complaint analysis
- Severity distribution
- Complaint evidence display
- Management response integration
- CSV report downloads

## 8. Automated Unit Tests & Bug Fixes

- **Offline Unit Test Suite (`python3 -m unittest discover -v`):** **10 passed, 0 failed** (covers prompt rendering without double-quoted `review_id`, field/evidence validation, empty review handling, API key lookup, and mocked Groq extraction & management response generation).
- **Live AI Response Fix:** Increased `max_completion_tokens` from `300` to `1500` in `management_response.py` (and `100` to `1000` in `groq_client.py`) so reasoning models (`openai/gpt-oss-120b`) do not exhaust tokens before emitting `message.content`.
- **Dashboard Usability Fix:** `app.py` now auto-loads the built-in 100-review dataset by default and provides a **Live AI Review Analyzer** directly on the **Overview** page so AI extraction and response generation are immediately accessible.

## 9. Conclusion

HotelIQ successfully processes hotel reviews, extracts
complaints using AI, analyzes complaint patterns and
provides a dashboard for hotel management.
