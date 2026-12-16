
from management_response import generate_management_response


# ==========================================
# 1. TEST INPUT
# ==========================================

review_text = (
    "The bathroom was dirty and had an unpleasant smell "
    "throughout my stay."
)

complaint = "Bathroom cleanliness was poor"

department = "Housekeeping"

severity = "Medium"


# ==========================================
# 2. DISPLAY TEST DETAILS
# ==========================================

print("\n" + "=" * 60)
print("HOTELIQ - MANAGEMENT RESPONSE GENERATOR")
print("=" * 60)

print("\nOriginal Customer Review:")
print(review_text)

print("\nExtracted Complaint:")
print(complaint)

print("\nDepartment:", department)
print("Severity:", severity)


# ==========================================
# 3. GENERATE MANAGEMENT RESPONSE
# ==========================================

print("\nGenerating management response...\n")

try:

    result = generate_management_response(
        review_text=review_text,
        complaint=complaint,
        department=department,
        severity=severity
    )

    # ==========================================
    # 4. DISPLAY GENERATED RESPONSE
    # ==========================================

    print("=" * 60)
    print("GENERATED MANAGEMENT RESPONSE")
    print("=" * 60)

    print("\n" + result)

    print("\n" + "=" * 60)
    print("SUCCESS: Management response generated!")
    print("=" * 60)


except Exception as error:

    print("\n" + "=" * 60)
    print("MANAGEMENT RESPONSE GENERATION FAILED")
    print("=" * 60)

    print("\nError details:")
    print(error)

    print("\nPlease check:")
    print("1. Groq API token availability.")
    print("2. GROQ_API_KEY in your .env file.")
    print("3. management_response.txt prompt file.")
    print("4. management_response.py implementation.")

    print("=" * 60)
