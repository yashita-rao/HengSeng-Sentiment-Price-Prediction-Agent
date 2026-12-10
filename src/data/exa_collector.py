
import os
import requests
from dotenv import load_dotenv


def search_exa(query, num_results=10, allow_run=False):

    if not allow_run:
        raise PermissionError(
            "Exa search is disabled. "
            "Explicit approval is required."
        )

    load_dotenv()

    api_key = os.getenv("EXA_API_KEY")

    if not api_key:
        raise ValueError("EXA_API_KEY is missing from .env")

    url = "https://api.exa.ai/search"

    headers = {
        "x-api-key": api_key,
        "Content-Type": "application/json"
    }

    payload = {
        "query": query,
        "type": "auto",
        "numResults": num_results,
        "contents": {
            "text": True
        }
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=60
    )

    response.raise_for_status()

    data = response.json()

    return data.get("results", [])
