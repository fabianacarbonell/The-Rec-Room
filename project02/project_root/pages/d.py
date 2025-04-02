import requests
import json

url = "https://api.tvmaze.com/shows/179"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print(json.dumps(data, indent=4))  # Pretty print JSON
else:
    print(f"Error: {response.status_code}")
