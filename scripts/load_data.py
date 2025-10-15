import pandas as pd
import os

file_path = os.path.join("data", "ab_data.csv")

if os.path.exists(file_path):
    data = pd.read_csv(file_path)
    print("\n✅ Dataset loaded successfully!")
    print(f"Rows: {data.shape[0]} | Columns: {data.shape[1]}")
    print("\nFirst 5 rows:")
    print(data.head())
else:
    print("❌ Dataset not found. Please check your path or run Step 5 again.")
