# src/read_excel.py

import pandas as pd
path = r"C:/Users/shola/dataproject/dataproject/data-engineering-ingestion-practice/data/sales.xlsx"

def read_excel_file(path, sheet_name):
    try:
        df = pd.read_excel(
            path,
            sheet_name="Sheet2"
        )

        print(df.head())

        return df

    except Exception as e:
        print(e)

read_excel_file(
    "data/sales.xlsx",
    "Sheet2"
)
