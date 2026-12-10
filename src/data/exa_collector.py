
import os

import requests
from dotenv import load_dotenv

from src.data.usage_limiter import reserve_request


def search_exa(query, num_results=10, allow_run=False):
    load_dotenv()

    # Live APIs must be explicitly enabled.
    live_enabled = os.getenv(
        "ENABLE_LIVE_APIS", "false"
    ).lower() == "true"

    if not live_enabled:
        raise PermissionError("Live APIs are disabled in this installation.")

    if not allow_run:
        raise PermissionError("Exa execution requires explicit approval.")

    api_key = os.getenv("EXA_API_KEY")

    if not api_key:
        raise ValueError("Your own EXA_API_KEY is missing.")

    monthly_limit = int(os.getenv("EXA_MONTHLY_LIMIT", "0"))

    # Reserve quota before contacting Exa.
    reserve_request("exa", monthly_limit)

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
