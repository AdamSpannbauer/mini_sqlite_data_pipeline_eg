import hashlib
from pathlib import Path

import requests
import pandas as pd


base_url = "https://docs.google.com/spreadsheets/d/19wbEykEbtL2E-e4XarAWT83O7shUmlzQ5QmcsGVPo9g"
# Use Google Sheets export endpoint with a param to set format as xlsx
endpoint = ""
params = {"": ""}

SOURCE_URL = requests.Request("GET", base_url + endpoint, params=params).prepare().url


def file_hash(file_path):
    if not file_path.exists():
        return None

    with open(file_path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def run_ingest(bronze_dir, ingestion_log_csv):
    Path(bronze_dir).mkdir(parents=True, exist_ok=True)

    # Use pandas to read the Excel file with sheet_name=None to get all sheets
    # workbook =

    ingestion_records = []
    total_raw_records = 0

    # Complete this for loop to iterate over the workbook dictionary items
    for __________, _____ in ________._____():
        output_file = Path(bronze_dir) / f"{sheet_name}.csv"
        sheet.to_csv(output_file, index=False)

        ingestion_record = {
            "sheet_name": sheet_name,
            "rows": len(sheet),
            "output_file": str(output_file),
            "hash": file_hash(output_file),
            "columns": list(sheet.columns),
            "bronze_status": "success" if len(sheet) > 0 else "empty",
            "bronze_notes": "" if len(sheet) > 0 else "no rows in sheet",
            "silver_status": "pending",
            "silver_notes": "",
        }
        ingestion_records.______(ingestion_record)

        total_raw_records += sheet.shape[0]

    # Convert the list of dictionary ingestion_record items
    # to a pandas DataFrame
    metadata_df = 
    metadata_df.to_csv(ingestion_log_csv, index=False)

    print(f"ingest: wrote {total_raw_records} total rows to CSVs in {bronze_dir}")
    print(
        f"ingest: wrote {metadata_df.shape[0]} rows to ingestion log {ingestion_log_csv}"
    )


if __name__ == "__main__":
    run_ingest(
        bronze_dir="data/raw",
        ingestion_log_csv="data/ingestion_log.csv",
    )
