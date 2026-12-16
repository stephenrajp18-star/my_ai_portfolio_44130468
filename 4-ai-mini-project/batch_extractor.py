
import json
import time
from pathlib import Path

import pandas as pd

from complaint_extractor import extract_complaints


# ==================================================
# 1. CONFIGURATION
# ==================================================

BASE_DIR = Path(__file__).resolve().parent

# Change this if your CSV is stored elsewhere.
INPUT_FILE = Path.home() / "Downloads" / "hotel_reviews_ai22_dataset.csv"

OUTPUT_FILE = (
    BASE_DIR / "data" / "complaint_extraction_results_v2.json"
)

ERROR_FILE = (
    BASE_DIR / "data" / "extraction_errors_v2.json"
)

REQUIRED_COLUMNS = [
    "review_id",
    "hotel_branch",
    "stay_month",
    "rating",
    "review_text"
]

DELAY_BETWEEN_REQUESTS = 0.5


# ==================================================
# 2. LOAD AND VALIDATE DATASET
# ==================================================

def load_dataset():

    print("\nLoading hotel review dataset...")

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {INPUT_FILE}"
        )

    df = pd.read_csv(INPUT_FILE)

    if df.empty:
        raise ValueError("Dataset is empty.")

    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Check missing values.
    if df[REQUIRED_COLUMNS].isnull().any().any():
        raise ValueError(
            "Dataset contains missing values in required columns."
        )

    # Check duplicate review IDs.
    if df["review_id"].duplicated().any():
        raise ValueError(
            "Duplicate review IDs found in dataset."
        )

    # Check rating values.
    df["rating"] = pd.to_numeric(
        df["rating"],
        errors="coerce"
    )

    if df["rating"].isnull().any():
        raise ValueError("Invalid rating values found.")

    if not df["rating"].between(1, 5).all():
        raise ValueError("Ratings must be between 1 and 5.")

    # Ensure text columns contain strings.
    df["review_id"] = df["review_id"].astype(str)
    df["review_text"] = df["review_text"].astype(str)

    print("Dataset loaded successfully.")
    print(f"Total reviews: {len(df)}")

    return df


# ==================================================
# 3. SAVE JSON OUTPUT
# ==================================================

def save_json(data, file_path):

    file_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(file_path, "w", encoding="utf-8") as file:

        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )


# ==================================================
# 4. PROCESS REVIEWS
# ==================================================

def process_reviews(df):

    all_results = []
    errors = []

    total_reviews = len(df)

    successful_reviews = 0
    failed_reviews = 0
    total_complaints = 0

    print("\n====================================")
    print(" HOTELIQ - BATCH COMPLAINT EXTRACTION")
    print("====================================")

    print(f"\nTotal reviews: {total_reviews}")

    for index, row in df.iterrows():

        review_id = row["review_id"]
        review_text = row["review_text"]

        print("\n" + "=" * 40)

        print(
            f"Processing {index + 1}/{total_reviews}"
        )

        print(f"Review ID: {review_id}")

        try:

            result = extract_complaints(
                review_id=review_id,
                review_text=review_text
            )

            # Add original review metadata.
            result["hotel_branch"] = str(
                row["hotel_branch"]
            )

            result["stay_month"] = str(
                row["stay_month"]
            )

            result["rating"] = int(
                row["rating"]
            )

            result["review_text"] = review_text

            all_results.append(result)

            successful_reviews += 1

            complaint_count = len(
                result["complaints"]
            )

            total_complaints += complaint_count

            print(
                f"Extracted complaints: {complaint_count}"
            )

        except Exception as error:

            failed_reviews += 1

            print(
                f"ERROR processing {review_id}: {error}"
            )

            errors.append({
                "review_id": review_id,
                "error": str(error)
            })

        # Save results after every review.
        save_json(
            all_results,
            OUTPUT_FILE
        )

        save_json(
            errors,
            ERROR_FILE
        )

        print(
            f"Progress: {index + 1}/{total_reviews}"
        )

        # Avoid sending requests too rapidly.
        if index < total_reviews - 1:
            time.sleep(DELAY_BETWEEN_REQUESTS)

    return (
        all_results,
        errors,
        successful_reviews,
        failed_reviews,
        total_complaints
    )


# ==================================================
# 5. DISPLAY FINAL SUMMARY
# ==================================================

def display_summary(
    total_reviews,
    successful_reviews,
    failed_reviews,
    total_complaints
):

    print("\n====================================")
    print(" BATCH EXTRACTION COMPLETED")
    print("====================================")

    print(f"Total reviews: {total_reviews}")

    print(
        f"Successful reviews: {successful_reviews}"
    )

    print(
        f"Failed reviews: {failed_reviews}"
    )

    print(
        f"Total complaints: {total_complaints}"
    )

    print("\nOutput files:")

    print(f"JSON output: {OUTPUT_FILE}")

    print(f"Error report: {ERROR_FILE}")

    if failed_reviews == 0:
        print("\nSUCCESS: All reviews processed!")

    else:
        print(
            "\nWARNING: Some reviews failed. "
            "Check the error report."
        )


# ==================================================
# 6. MAIN EXECUTION
# ==================================================

def main():

    try:

        df = load_dataset()

        results = process_reviews(df)

        (
            all_results,
            errors,
            successful_reviews,
            failed_reviews,
            total_complaints
        ) = results

        display_summary(
            total_reviews=len(df),
            successful_reviews=successful_reviews,
            failed_reviews=failed_reviews,
            total_complaints=total_complaints
        )

    except Exception as error:

        print("\nBATCH PROCESSING FAILED")

        print(f"Reason: {error}")


if __name__ == "__main__":
    main()
