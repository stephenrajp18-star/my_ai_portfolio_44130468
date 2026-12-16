
from groq_client import test_groq_connection

try:
    result = test_groq_connection()

    print("\nGroq Response:")
    print(result)

    print("\nSUCCESS: Groq API is connected!")

except Exception as e:
    print("\nGroq connection failed.")
    print("Error:", str(e))
