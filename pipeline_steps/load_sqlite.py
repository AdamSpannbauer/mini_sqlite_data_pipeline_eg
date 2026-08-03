import pandas as pd


# Write a function that will:
#   * read the silver and log data to pd.DataFrames
#   * write the DataFrames to sql
#   * prints some status message
#
# The example/expected usage is shown at the bottom of this file
def run_load():
    pass


if __name__ == "__main__":
    import sqlalchemy

    engine = sqlalchemy.create_engine("sqlite:///pipeline.db")

    run_load(
        silver_csv="data/silver/checkouts.csv",
        ingestion_log_csv="data/ingestion_log.csv",
        sql_engine=engine,
        if_exists="replace",
    )
