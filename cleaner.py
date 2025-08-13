from pathlib import Path

# Change to your folder path
folder = Path("en")

for file in folder.glob("*.csv"):
    if "_" in file.stem:
        new_name = file.stem[:file.stem.rfind("_")] + ".csv"
        file.rename(file.with_name(new_name))

print("Renaming complete.")
