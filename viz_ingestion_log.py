from pathlib import Path

import pandas as pd
import sqlalchemy

import seaborn as sns
import matplotlib.pyplot as plt

engine = sqlalchemy.create_engine("sqlite:///pipeline.db")
log = pd.read_sql("SELECT * FROM ingestion_log", engine)

unsuccessful = log[log["silver_status"] != "success"]
print(unsuccessful[["sheet_name", "silver_status", "silver_notes"]])

status_counts = log["silver_status"].value_counts().reset_index()
status_counts.columns = ["silver_status", "files"]

sns.barplot(data=status_counts, x="silver_status", y="files")
plt.title("Files by Silver Status")
plt.show()
