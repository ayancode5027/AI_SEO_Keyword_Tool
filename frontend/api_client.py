import requests

BASE_URL = "https://ai-seo-keyword-tool.vercel.app/"

def analyze_keyword(keyword):

    response = requests.post(
        f"{BASE_URL}/analyze",
        json={
            "keyword": keyword
        }
    )

    return response.json()