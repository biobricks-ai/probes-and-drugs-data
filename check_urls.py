import requests

urls = [
    "https://www.probes-drugs.org/downloads/probes_and_drugs.csv.gz",
    "https://www.probes-drugs.org/download/probes_and_drugs.csv.gz",
    "https://www.probes-drugs.org/static/downloads/probes_and_drugs.csv.gz",
    "https://www.probes-drugs.org/files/probes_and_drugs.csv.gz",
    "https://www.probes-drugs.org/data/probes_and_drugs.csv.gz"
]

for url in urls:
    try:
        r = requests.head(url)
        print(f"{url}: {r.status_code}")
    except Exception as e:
        print(f"{url}: Error {e}")
