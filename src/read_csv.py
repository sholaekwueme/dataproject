# src/read_csv.py

import pandas as pd
path = r"C:/Users/shola/dataproject/dataproject/data-engineering-ingestion-practice/data/sales.csv"
def read_csv_file(path):
    try:
        df = pd.read_csv(path)

        print("\nFirst 5 Rows:")
        print(df.head())

        print("\nData Information:")
        print(df.info())

        return df

    except Exception as e:
        print(f"Error: {e}")

read_csv_file("data/sales.csv")
