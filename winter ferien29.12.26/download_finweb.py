from datasets import load_dataset
import pandas as pd

dataframe = pd.read_parquet("000_00000.parquet")
dataframe.to_json("daten.json",orient="records", lines=True, index=False)

