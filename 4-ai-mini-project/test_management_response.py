import sys
import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import management_response
from management_response import build_management_prompt, generate_management_response


class TestManagementResponse(unittest.TestCase):
    """Unit tests for management response prompt building and generation."""

    def test_build_management_prompt_replaces_placeholders(self):
        prompt = build_management_prompt(
            review_text="The bathroom was dirty.",
            complaint="Bathroom cleanliness issue",
            department="Housekeeping",
            severity="Medium",
        )
        self.assertIn("The bathroom was dirty.", prompt)
        self.assertIn("Housekeeping", prompt)
        self.assertNotIn("{{REVIEW_TEXT}}", prompt)

    def test_generate_management_response_uses_sufficient_token_budget(self):
        mock_client = MagicMock()
        mock_client.chat.completions.create.return_value = SimpleNamespace(
            choices=[
                SimpleNamespace(
                    message=SimpleNamespace(
                        content=(
                            "Thank you for sharing your feedback. We sincerely regret "
                            "the housekeeping shortfall during your stay and have alerted "
                            "our Housekeeping team to inspect and resolve this immediately."
                        )
                    )
                )
            ]
        )

        with patch.object(management_response, "client", mock_client):
            reply = generate_management_response(
                review_text="The bathroom was dirty.",
                complaint="Bathroom cleanliness was poor",
                department="Housekeeping",
                severity="Medium",
            )

        self.assertIn("Housekeeping", reply)
        call_kwargs = mock_client.chat.completions.create.call_args.kwargs
        self.assertGreaterEqual(call_kwargs["max_completion_tokens"], 1000)

    def test_generate_management_response_rejects_invalid_department(self):
        with self.assertRaises(ValueError):
            generate_management_response(
                review_text="Dirty room",
                complaint="Dirty room",
                department="InvalidDept",
                severity="Medium",
            )


def run_live_test():
    result = generate_management_response(
        review_text="The bathroom was dirty and had an unpleasant smell throughout my stay.",
        complaint="Bathroom cleanliness was poor",
        department="Housekeeping",
        severity="Medium",
    )
    print("\nGENERATED MANAGEMENT RESPONSE:\n")
    print(result)


if __name__ == "__main__":
    if "--live" in sys.argv:
        run_live_test()
    else:
        unittest.main()
