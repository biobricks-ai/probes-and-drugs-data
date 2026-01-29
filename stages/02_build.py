import pandas as pd
import os

input_path = "download/probes_and_drugs.csv"
output_path = "brick/data.parquet"

os.makedirs(os.path.dirname(output_path), exist_ok=True)

print(f"Reading {input_path}...")
try:
    # Try comma first
    df = pd.read_csv(input_path, low_memory=False)
except Exception as e:
    print(f"Error reading with comma: {e}")
    try:
        df = pd.read_csv(input_path, sep=';', low_memory=False)
    except Exception as e2:
        print(f"Error reading with semicolon: {e2}")
        exit(1)

print(f"Columns found: {len(df.columns)}")
print(df.columns.tolist())

# Normalize columns
df.columns = df.columns.str.lower().str.strip().str.replace(' ', '_').str.replace('-', '_').str.replace('.', '_')

# Rename common chemical columns
renames = {}
for col in df.columns:
    if col in ['smiles', 'canonical_smiles', 'structure']:
        renames[col] = 'smiles'
    elif col in ['inchi']:
        renames[col] = 'inchi'
    elif col in ['inchikey']:
        renames[col] = 'inchikey'

if renames:
    print(f"Renaming columns: {renames}")
    df.rename(columns=renames, inplace=True)

# Ensure smiles is present if possible
if 'smiles' not in df.columns:
    print("WARNING: No SMILES column found.")
else:
    print("SMILES column present.")

print(f"Saving {len(df)} rows to {output_path}...")
df.to_parquet(output_path, index=False)
print("Build complete.")
