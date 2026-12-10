
import os
from urllib.parse import quote

import requests
from dotenv import load_dotenv


def collect_from_apify(actor_id, actor_input, allow_run=False):
    # Safety guard: block Actor execution by default.
    if not allow_run:
        raise PermissionError(
            "Apify Actor execution is disabled. "
            "Explicit approval is required before running an Actor."
        )

    load_dotenv()

    token = os.getenv("APIFY_API_TOKEN")

    if not token:
        raise ValueError("APIFY_API_TOKEN is missing from .env")

    if not actor_id:
        raise ValueError("Actor ID is required")

    encoded_actor_id = quote(actor_id, safe="~")

    url = (
        "https://api.apify.com/v2/actors/"
        f"{encoded_actor_id}/run-sync-get-dataset-items"
    )

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    response = requests.post(
        url,
        headers=headers,
        json=actor_input,
        timeout=310
    )

    response.raise_for_status()

    records = response.json()

    if not isinstance(records, list):
        raise ValueError("Unexpected Apify response format")

    return records
