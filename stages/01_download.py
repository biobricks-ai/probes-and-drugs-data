import requests
import os

# Hardcoded URL based on exploration (User-Agent required)
url = "https://www.probes-drugs.org/media/download/compounds/pd_export_02_2025_compounds_standardized.csv"
output_path = "download/probes_and_drugs.csv"

os.makedirs(os.path.dirname(output_path), exist_ok=True)

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

print(f"Downloading {url} to {output_path}...")
response = requests.get(url, headers=headers, stream=True)
response.raise_for_status()

with open(output_path, "wb") as f:
    for chunk in response.iter_content(chunk_size=8192):
        f.write(chunk)

print("Download complete.")
