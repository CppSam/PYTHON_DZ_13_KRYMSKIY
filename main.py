import requests
import json
import os

API_KEY = os.environ.get("VT_API_KEY", "API_КЛЮЧ")
TARGET_IP = "8.8.8.8"

def get_vt_ip_report(ip_address, api_key):
    url = f"https://www.virustotal.com/api/v3/ip_addresses/{ip_address}"
    headers = {
        "accept": "application/json",
        "x-apikey": api_key
    }
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"API Error: {e}")
        return None

if __name__ == "__main__":
    if API_KEY == "API_КЛЮЧ":
        print("Error")
    else:
        data = get_vt_ip_report(TARGET_IP, API_KEY)
        if data:
            print(json.dumps(data, indent=4))