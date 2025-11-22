import pandas as pd
import os

file_path = "c:/Users/jibra/OneDrive/Desktop/internship/Expected Output.xlsx"

try:
    df = pd.read_excel(file_path)
    print("--- Excel Columns ---")
    print(df.columns.tolist())
    print("\n--- First 5 Rows ---")
    print(df.head().to_string())
except Exception as e:
    print(f"Error reading excel: {e}")
