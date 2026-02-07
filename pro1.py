import requests

site = input("Enter website URL (example https://google.com): ")

try:
    r = requests.get(site)
    print("Status Code:", r.status_code)
except:
    print("Website not reachable")