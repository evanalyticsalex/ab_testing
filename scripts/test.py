import pandas as pd
import os

file_path = "...data/ab_data.csv"  # adjust name if different

if os.path.exists(file_path):
    data = pd.read_csv(file_path)
    print(data.head())
    print(data.info())
else:
    print("Dataset not found. Check your path or download step.")
