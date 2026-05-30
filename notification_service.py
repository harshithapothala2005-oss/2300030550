import requests
from datetime import datetime
from logging_middleware import log_event

API_URL = "http://4.224.186.213/evaluation-service/notifications"

TOKEN = "PASTE_YOUR_TOKEN_HERE"

headers = {
    "Authorization": f"Bearer {TOKEN}"
}

response = requests.get(API_URL, headers=headers)

print("Status Code:", response.status_code)

if response.status_code != 200:
    print("API Error Response:", response.text)
    exit()

data = response.json()

log_event("Fetched notifications successfully")

if "notifications" not in data:
    print("Unexpected response format:", data)
    exit()

notifications = data["notifications"]

PRIORITY = {
    "Result": 4,
    "Placement": 3,
    "Fees": 2,
    "Event": 1
}

notifications.sort(
    key=lambda n: (
        PRIORITY.get(n.get("Type", ""), 0),
        datetime.strptime(n.get("Timestamp"), "%Y-%m-%d %H:%M:%S")
    ),
    reverse=True
)


top10 = notifications[:10]

print("\nTOP 10 NOTIFICATIONS\n")

for i, n in enumerate(top10, 1):
    print(
        f"{i}. {n['Type']} | {n['Message']} | {n['Timestamp']}"
    )