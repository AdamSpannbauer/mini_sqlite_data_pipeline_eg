# imports:

# If you get lost to where you are
print("Running in work directory:", os.getcwd())

# (as a begginner, I'd say avoid doing this in "real" code)
# also as a beginner look into __file__ and __name__
# os.chdir(os.path.dirname(__file__))
# print("Running in work directory:", os.getcwd())


engine = sqlalchemy.create_engine("sqlite:///pipeline.db")


def main():
    run_ingest(
        bronze_dir="data/raw",
        ingestion_log_csv="data/ingestion_log.csv",
    )

    run_clean(
        ingestion_log_csv="data/ingestion_log.csv",
        silver_csv="data/silver/checkouts.csv",
    )

    run_load(
        silver_csv="data/silver/checkouts.csv",
        ingestion_log_csv="data/ingestion_log.csv",
        sql_engine=engine,
        if_exists="replace",
    )
