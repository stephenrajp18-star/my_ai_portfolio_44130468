
from complaint_extractor import extract_complaints


# ==========================================
# TEST DATA
# ==========================================

test_reviews = [
    {
        "review_id": "TEST001",
        "review_text": "The room was clean and the staff were friendly.",
        "expected": 0
    },
    {
        "review_id": "TEST002",
        "review_text": "The bathroom was dirty and the air conditioning was not working.",
        "expected": 2
    },
    {
        "review_id": "TEST003",
        "review_text": "Breakfast was excellent, but the food service was very slow.",
        "expected": 1
    },
    {
        "review_id": "TEST004",
        "review_text": "The check-in process took too long and the staff communication was unclear.",
        "expected": 2
    },
    {
    "review_id": "TEST005",
    "review_text": "The hotel charged me twice and refused to correct the invoice.",
    "expected": 1
    },
    
    {
        "review_id": "TEST006",
        "review_text": "The neighbourhood around the hotel was dirty.",
        "expected": 0
    },
    {
        "review_id": "TEST007",
        "review_text": "The room had a low ceiling.",
        "expected": 0
    },
    {
        "review_id": "TEST008",
        "review_text": "The bathroom smelled terrible throughout my stay.",
        "expected": 1
    },
    {
    "review_id": "TEST009",
    "review_text": "The hotel charged me twice and the invoice was never corrected.",
    "expected": 2
    },

    {
    "review_id": "TEST010",
    "review_text": "The hotel Wi-Fi kept disconnecting throughout my stay.",
    "expected": 1
    }
]


# ==========================================
# RUN TESTS
# ==========================================

passed = 0
failed = 0

for review in test_reviews:

    print("\n" + "=" * 60)
    print("Review:", review["review_id"])
    print("Original:", review["review_text"])

    try:
        result = extract_complaints(
            review["review_id"],
            review["review_text"]
        )

        complaints = result["complaints"]

        print("\nExtracted complaints:")

        if complaints:
            for complaint in complaints:
                print(complaint)
        else:
            print("No complaints detected.")

        actual = len(complaints)
        expected = review["expected"]

        if actual == expected:
            print(f"\nPASS: Expected {expected}, received {actual}")
            passed += 1
        else:
            print(f"\nFAIL: Expected {expected}, received {actual}")
            failed += 1

        # Check that every evidence phrase exists in the review.
        for complaint in complaints:
            evidence = complaint["evidence"]

            if evidence.casefold() not in review["review_text"].casefold():
                print("FAIL: Evidence not found in original review!")
                failed += 1
                break

    except Exception as error:
        print("\nERROR:", error)
        failed += 1


# ==========================================
# FINAL SUMMARY
# ==========================================

print("\n" + "=" * 60)
print("TEST SUMMARY")
print("=" * 60)

print("Total tests:", len(test_reviews))
print("Passed:", passed)
print("Failed:", failed)

if failed == 0:
    print("\nAll tests passed!")
else:
    print("\nSome tests need improvement.")
