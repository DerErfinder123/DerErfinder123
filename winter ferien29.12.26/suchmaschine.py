import csv
import pandas as pd
all_with_query = {}

print("willkommen")
suchbegriff1 = input("gib deinen Suchbegriff ein:")
min_vorkomen1 = int(input("threshold"))
dataframe1 = pd.read_parquet("daten.parquet", columns=["metadata","text"])
def such(dataframe, suchbegriff, min_vorkommen):
    for idx in range(len(dataframe)):
        text = dataframe.get("text")[idx]
        metadata = dataframe.get("metadata")[idx]
        if suchbegriff in text and text.count(suchbegriff) > min_vorkommen :
            print(metadata["url"] + " ")
            print(text.count(suchbegriff))
            all_with_query[metadata["url"]] = text.count(suchbegriff)
    all_ergebnisse_sortiert = dict(sorted(all_with_query.items(), key=lambda x: x[1], reverse=True))
    return all_ergebnisse_sortiert
print(such(dataframe=dataframe1, suchbegriff=suchbegriff1, min_vorkommen=min_vorkomen1))

