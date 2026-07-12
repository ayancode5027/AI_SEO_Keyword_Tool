import os
import requests
from dotenv import load_dotenv

load_dotenv()

SERP_API_KEY = os.getenv("SERP_API_KEY")


def get_google_results(keyword: str):

    url = "https://serpapi.com/search"

    params = {
        "engine": "google",
        "q": keyword,
        "api_key": SERP_API_KEY,
        "num": 10
    }

    try:

        response = requests.get(url, params=params, timeout=20)

        response.raise_for_status()

        data = response.json()

        return data

    except Exception as e:

        return {
            "error": str(e),
            "organic_results": [],
            "people_also_ask": [],
            "related_searches": []
        }