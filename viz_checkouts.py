from pathlib import Path

import pandas as pd
import sqlalchemy

import seaborn as sns
import matplotlib.pyplot as plt

engine = sqlalchemy.create_engine("sqlite:///pipeline.db")
checkouts = pd.read_sql("SELECT * FROM silver_checkouts", engine)

counts = checkouts["item_type"].value_counts().reset_index()
counts.columns = ["item_type", "checkouts"]

sns.barplot(data=counts, y="item_type", x="checkouts")
plt.title("Checkouts by Item Type")
plt.show()
