import requests

BASE_URL = "http://127.0.0.1:8000"

def analyze_keyword(keyword):

    response = requests.post(
        f"{BASE_URL}/analyze",
        json={
            "keyword": keyword
        }
    )

    return response.json()