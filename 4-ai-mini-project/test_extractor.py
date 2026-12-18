import json
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import complaint_extractor
from complaint_extractor import build_prompt, extract_complaints


def _make_mock_client(payload_dict):
    """Create a mock Groq client returning JSON content from payload_dict."""
    mock_client = MagicMock()
    mock_client.chat.completions.create.return_value = SimpleNamespace(
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(content=json.dumps(payload_dict))
            )
        ]
    )
    return mock_client


class TestComplaintExtractor(unittest.TestCase):
    """Unit tests for prompt building and structured complaint extraction."""

    def test_build_prompt_does_not_double_quote_review_id(self):
        prompt = build_prompt("REV001", "The AC was broken.")
        self.assertIn('"review_id": "REV001"', prompt)
        self.assertNotIn('""REV001""', prompt)

    def test_extract_complaints_validates_fields_and_evidence(self):
        review_text = "The bathroom was dirty and the air conditioning was not working."
        payload = {
            "review_id": "TEST002",
            "complaints": [
                {
                    "complaint": "Dirty bathroom",
                    "department": "Housekeeping",
                    "severity": "Medium",
                    "evidence": "bathroom was dirty",
                },
                {
                    "complaint": "Air conditioning not working",
                    "department": "Maintenance",
                    "severity": "High",
                    "evidence": "air conditioning was not working",
                },
                {
                    "complaint": "Hallucinated evidence",
                    "department": "Food",
                    "severity": "Low",
                    "evidence": "breakfast was cold",
                },
                {
                    "complaint": "Invalid department",
                    "department": "Security",
                    "severity": "Low",
                    "evidence": "bathroom was dirty",
                },
            ],
        }

        with patch.object(complaint_extractor, "client", _make_mock_client(payload)):
            result = extract_complaints("TEST002", review_text)

        self.assertEqual(result["review_id"], "TEST002")
        self.assertEqual(len(result["complaints"]), 2)
        self.assertEqual(result["complaints"][0]["department"], "Housekeeping")
        self.assertEqual(result["complaints"][1]["department"], "Maintenance")

    def test_extract_complaints_handles_empty_complaints_list(self):
        payload = {"review_id": "TEST001", "complaints": []}
        with patch.object(complaint_extractor, "client", _make_mock_client(payload)):
            result = extract_complaints(
                "TEST001", "The room was clean and the staff were friendly."
            )
        self.assertEqual(result, {"review_id": "TEST001", "complaints": []})

    def test_extract_complaints_rejects_empty_review(self):
        with self.assertRaises(ValueError):
            extract_complaints("TEST000", "   ")


# ==========================================
# OPTIONAL LIVE INTEGRATION TEST SUITE
# ==========================================

test_reviews = [
    {
        "review_id": "TEST001",
        "review_text": "The room was clean and the staff were friendly.",
        "expected": 0,
    },
    {
        "review_id": "TEST002",
        "review_text": "The bathroom was dirty and the air conditioning was not working.",
        "expected": 2,
    },
    {
        "review_id": "TEST003",
        "review_text": "Breakfast was excellent, but the food service was very slow.",
        "expected": 1,
    },
    {
        "review_id": "TEST004",
        "review_text": "The check-in process took too long and the staff communication was unclear.",
        "expected": 2,
    },
    {
        "review_id": "TEST005",
        "review_text": "The hotel charged me twice and refused to correct the invoice.",
        "expected": 1,
    },
    {
        "review_id": "TEST006",
        "review_text": "The neighbourhood around the hotel was dirty.",
        "expected": 0,
    },
    {
        "review_id": "TEST007",
        "review_text": "The room had a low ceiling.",
        "expected": 0,
    },
    {
        "review_id": "TEST008",
        "review_text": "The bathroom smelled terrible throughout my stay.",
        "expected": 1,
    },
    {
        "review_id": "TEST009",
        "review_text": "The hotel charged me twice and the invoice was never corrected.",
        "expected": 2,
    },
    {
        "review_id": "TEST010",
        "review_text": "The hotel Wi-Fi kept disconnecting throughout my stay.",
        "expected": 1,
    },
]


def run_live_tests():
    passed = 0
    failed = 0

    for review in test_reviews:
        print("\n" + "=" * 60)
        print("Review:", review["review_id"])
        print("Original:", review["review_text"])

        try:
            result = extract_complaints(review["review_id"], review["review_text"])
            complaints = result["complaints"]
            actual = len(complaints)
            expected = review["expected"]

            if actual == expected:
                print(f"\nPASS: Expected {expected}, received {actual}")
                passed += 1
            else:
                print(f"\nFAIL: Expected {expected}, received {actual}")
                failed += 1
        except Exception as error:
            print("\nERROR:", error)
            failed += 1

    print(f"\nTotal: {len(test_reviews)} | Passed: {passed} | Failed: {failed}")


if __name__ == "__main__":
    if "--live" in sys.argv:
        run_live_tests()
    else:
        unittest.main()
