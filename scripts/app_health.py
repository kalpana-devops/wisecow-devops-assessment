import sys
import requests
import urllib3
from datetime import datetime

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

url = sys.argv[1] if len(sys.argv) > 1 else "https://wisecow.local"
now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

try:
    response = requests.get(url, verify=False, timeout=5)
    if 200 <= response.status_code < 400:
        print(f"[{now}] STATUS: UP | {url} returned HTTP {response.status_code}")
    else:
        print(f"[{now}] STATUS: DOWN | {url} returned HTTP {response.status_code}")
except requests.RequestException as e:
    print(f"[{now}] STATUS: DOWN | {url} unreachable ({e})")
