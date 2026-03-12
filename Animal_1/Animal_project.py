import os
import pandas as pd

# Folder path where PDFs exist
path = r"C:\Users\madhu\Downloads\archive\Pdf"

# Get PDF filenames
pdf_files = [f for f in os.listdir(path) if f.lower().endswith(".pdf")]

# Sort by filename length
top5_longest = sorted(pdf_files, key=len, reverse=True)[:5]

# Create dataframe
df = pd.DataFrame(top5_longest, columns=["Animal"])

print(df)

# Save output CSV
df.to_csv(r"C:\Users\madhu\Downloads\animal\animal_output.csv", index=False)