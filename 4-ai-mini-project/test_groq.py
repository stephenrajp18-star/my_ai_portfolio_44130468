import os
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import groq_client
from groq_client import check_groq_connection, get_api_key


class TestGroqClient(unittest.TestCase):
    """Unit tests for Groq API key lookup and connection helper."""

    def test_get_api_key_prefers_explicit_override(self):
        self.assertEqual(get_api_key("test-override-key"), "test-override-key")

    def test_get_api_key_reads_environment(self):
        with patch.dict(os.environ, {"GROQ_API_KEY": "env-test-key"}, clear=False):
            self.assertEqual(get_api_key(), "env-test-key")

    def test_groq_connection_returns_model_message(self):
        mock_client = MagicMock()
        mock_client.chat.completions.create.return_value = SimpleNamespace(
            choices=[
                SimpleNamespace(
                    message=SimpleNamespace(content="Groq API connection successful!")
                )
            ]
        )

        with patch.object(groq_client, "client", mock_client):
            result = check_groq_connection()

        self.assertEqual(result, "Groq API connection successful!")


def run_live_test():
    try:
        result = check_groq_connection()
        print("\nGroq Response:")
        print(result)
        print("\nSUCCESS: Groq API is connected!")
    except Exception as error:
        print("\nGroq connection failed.")
        print("Error:", str(error))


if __name__ == "__main__":
    if "--live" in sys.argv:
        run_live_test()
    else:
        unittest.main()
