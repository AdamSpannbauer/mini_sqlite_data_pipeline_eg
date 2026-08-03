from pathlib import Path

import pandas as pd


def run_clean(ingestion_log_csv, silver_csv):
    Path(silver_csv).parent.mkdir(parents=True, exist_ok=True)

    # Read and filter to just successful bronze files
    log = pd.read_csv(ingestion_log_csv)
    log["silver_notes"] = log["silver_notes"].fillna("").astype(str)

    # Filter to just successful bronze files
    successful_files = 

    # Check for duplicate hashes
    duplicate_hashes = successful_files["hash"].duplicated(keep=False)

    # ASSUMPTION ALERT! - Assume that the first successful file has the correct cols
    expected_columns = successful_files["columns"].iloc[0]

    checkouts_list = []
    for row_index, row in successful_files.iterrows():
        raw_file = row["output_file"]

        if row["hash"] in successful_files.loc[duplicate_hashes, "hash"].values:
            log.loc[row_index, "silver_status"] = "needs_review"
            log.loc[row_index, "silver_notes"] = "duplicate file hash"
            continue

        if row["columns"] != expected_columns:
            log.loc[row_index, "silver_status"] = "needs_review"
            log.loc[row_index, "silver_notes"] = "columns changed"
            continue

        daily_checkouts = pd.read_csv(raw_file)
        daily_checkouts["source_file"] = raw_file
        checkouts_list.append(daily_checkouts)
        log.loc[row_index, "silver_status"] = "success"

    log.loc[log["bronze_status"] == "empty", "silver_status"] = "skipped"
    log.loc[log["bronze_status"] == "empty", "silver_notes"] = "empty raw file"

    checkouts = pd.concat(checkouts_list, ignore_index=True)
    checkouts["duplicate_checkout_id"] = checkouts["checkout_id"].duplicated(keep=False)
    checkouts.to_csv(silver_csv, index=False)
    log.to_csv(ingestion_log_csv, index=False)

    print(f"clean: wrote {len(checkouts)} rows to {silver_csv}")


if __name__ == "__main__":
    run_clean(
        ingestion_log_csv="data/ingestion_log.csv",
        silver_csv="data/silver/checkouts.csv",
    )
