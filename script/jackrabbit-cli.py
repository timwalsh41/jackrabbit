import argparse

import requests
from dotenv import load_dotenv

# ruff: disable[T201]

# ===========================================

load_dotenv()

# HOST = 'http://localhost:' + os.getenv('PORT')
HOST = "http://localhost:8080"
API_ROOT = HOST + "/api/v1"
TICKET_DETAIL_URL = API_ROOT + "/tickets"

parser = argparse.ArgumentParser()
parser.add_argument("ticket_id")
args = parser.parse_args()

ticket_url = TICKET_DETAIL_URL + "/" + args.ticket_id
# print(ticket_url)
resp = requests.get(ticket_url)

if resp.status_code != 200:
    print(f"Error {resp.status_code}: {resp.json()['detail']}")
    exit(1)

# ==========================================

js = resp.json()
print(js["full_id"] + ": " + js["title"])
print(js["status"])
print("\n=== DESCRIPTION ===")
print(js["description"])
print("\n=== APPROACH ===")
print(js["approach"])

print("\n=== KEYS ===")
for k in js.keys():
    print(k)
