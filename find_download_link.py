import requests

url = "https://www.probes-drugs.org/"
try:
    r = requests.get(url)
    if "download" in r.text.lower():
        print("Found 'download' in text.")
        # Print lines containing download
        for line in r.text.split('\n'):
            if "download" in line.lower():
                print(line.strip())
    else:
        print("Did not find 'download'.")
except Exception as e:
    print(e)
