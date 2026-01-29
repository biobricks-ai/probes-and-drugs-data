import requests

url = "https://www.probes-drugs.org/"
try:
    r = requests.get(url)
    print(r.text[:1000]) # Print start of page
except Exception as e:
    print(e)
