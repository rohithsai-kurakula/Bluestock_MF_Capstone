import os
import re
import shutil

raw_path = "data/raw"

for file in os.listdir(raw_path):
    old_path = os.path.join(raw_path, file)
    
    # Move PDFs to reports folder
    if file.lower().endswith(".pdf"):
        shutil.move(old_path, os.path.join("reports", file))
        print("Moved PDF:", file)
        continue
    
    # Remove number prefix from CSV name
    new_name = re.sub(r"^\d+-[a-f0-9]+-", "", file)
    new_path = os.path.join(raw_path, new_name)
    
    if file != new_name:
        os.rename(old_path, new_path)
        print("Renamed:", new_name)

print("Done")
print(os.listdir(raw_path))