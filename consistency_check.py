from pathlib import Path

base_folder = Path(__file__).parent  # script's own location

# Get only non-hidden direct subfolders
subfolders = [f for f in base_folder.iterdir() if f.is_dir() and not f.name.startswith(".")]

# Pick the first subfolder as ground truth
ref_folder = subfolders[0]
ref_files = {f.name for f in ref_folder.iterdir() if f.is_file()}

print(f"Using '{ref_folder.name}' as ground truth.")

# Compare others to reference
for folder in subfolders[1:]:
    files = {f.name for f in folder.iterdir() if f.is_file()}

    missing = ref_files - files
    extra = files - ref_files

    if missing or extra:
        if missing:
            print(f"{folder.name} is missing: {', '.join(sorted(missing))}")
        if extra:
            print(f"{folder.name} has extra: {', '.join(sorted(extra))}")
