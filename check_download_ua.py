import requests

url = "https://www.probes-drugs.org/download"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

try:
    r = requests.get(url, headers=headers)
    print(f"Status: {r.status_code}")
    if r.status_code == 200:
        print("Success.")
        for line in r.text.split('\n'):
            if "href" in line and (".csv" in line or ".gz" in line or "zip" in line):
                print(line.strip())
except Exception as e:
    print(e)
