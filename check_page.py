import requests

url = "https://www.probes-drugs.org/downloads"
try:
    r = requests.get(url)
    print(r.text)
except Exception as e:
    print(e)
