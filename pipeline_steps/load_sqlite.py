import pandas as pd


def run_load(silver_csv, ingestion_log_csv, sql_engine, if_exists="replace"):
    checkouts = pd.read_csv(silver_csv)
    ingestion_log = pd.read_csv(ingestion_log_csv)

    checkouts.to_sql("silver_checkouts", sql_engine, if_exists=if_exists, index=False)
    ingestion_log.to_sql("ingestion_log", sql_engine, if_exists=if_exists, index=False)

    print(f"load: loaded {len(checkouts)} rows to silver_checkouts")


if __name__ == "__main__":
    import sqlalchemy

    engine = sqlalchemy.create_engine("sqlite:///pipeline.db")

    run_load(
        silver_csv="data/silver/checkouts.csv",
        ingestion_log_csv="data/ingestion_log.csv",
        sql_engine=engine,
        if_exists="replace",
    )
