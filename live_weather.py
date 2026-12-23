import requests

url = "https://wttr.in"

print("Delhi ka live weather data fetch ho raha hai...")

try:
    response = requests.get(url, timeout=10)
    if response.status_code == 200:
        print("\n--- Live Weather Information ---")
        print(response.text.strip())
    else:
        print(f"Server Response Error! Code: {response.status_code}")
except requests.exceptions.RequestException as e:
    print(f"Network Error Occurred: {e}")