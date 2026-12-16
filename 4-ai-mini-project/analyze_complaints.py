
import json
from pathlib import Path

import pandas as pd


# Load V2 results
FILE_PATH = Path("data/complaint_extraction_results_v2.json")

with open(FILE_PATH, "r", encoding="utf-8") as file:
    reviews = json.load(file)


# Convert nested complaints into a flat table
rows = []

for review in reviews:
    for complaint in review["complaints"]:
        rows.append({
            "review_id": review["review_id"],
            "hotel_branch": review["hotel_branch"],
            "stay_month": review["stay_month"],
            "rating": review["rating"],
            "complaint": complaint["complaint"],
            "department": complaint["department"],
            "severity": complaint["severity"],
            "evidence": complaint["evidence"]
        })


df = pd.DataFrame(rows)

print("\n====================================")
print(" HOTELIQ - COMPLAINT ANALYTICS")
print("====================================")

print("\nTotal complaints:", len(df))

print("\n1. DEPARTMENT-WISE COMPLAINTS")
print(df["department"].value_counts().to_string())

print("\n2. SEVERITY DISTRIBUTION")
print(df["severity"].value_counts().to_string())

print("\n3. BRANCH-WISE COMPLAINTS")
print(df["hotel_branch"].value_counts().head(10).to_string())

print("\n4. MONTH-WISE COMPLAINTS")
print(df["stay_month"].value_counts().to_string())

print("\n5. COMPLAINT DETAILS")
print(df.head(10).to_string(index=False))

# Export flat CSV
output_path = Path("data/complaints_analysis_v2.csv")
df.to_csv(output_path, index=False)

print("\nCSV exported successfully:")
print(output_path)
