import pandas as pd
from pathlib import Path

# Change to your folder path
folder = Path("bn")

for xlsx_path in folder.glob("*.xlsx"):
    csv_path = xlsx_path.with_suffix(".csv")
    df = pd.read_excel(xlsx_path)
    df.to_csv(csv_path, index=False)
    xlsx_path.unlink()  # delete the original file

print("Conversion complete. All .xlsx files replaced with .csv.")
