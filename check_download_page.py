import requests

url = "https://www.probes-drugs.org/download/"
try:
    r = requests.get(url)
    print(f"Status: {r.status_code}")
    if r.status_code == 200:
        print("Success. content snippet:")
        print(r.text[:500])
        # Look for file links
        for line in r.text.split('\n'):
            if ".csv" in line or ".gz" in line or "zip" in line:
                print(line.strip())
except Exception as e:
    print(e)
