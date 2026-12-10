
import os
from urllib.parse import quote

import requests
from dotenv import load_dotenv

from src.data.usage_limiter import reserve_request


def collect_from_apify(actor_id, actor_input, allow_run=False):
    load_dotenv()

    # Independent safety switches: both must be enabled.
    live_enabled = os.getenv(
        "ENABLE_LIVE_APIS", "false"
    ).lower() == "true"

    if not live_enabled:
        raise PermissionError("Live APIs are disabled in this installation.")

    if not allow_run:
        raise PermissionError("Apify execution requires explicit approval.")

    token = os.getenv("APIFY_API_TOKEN")

    if not token:
        raise ValueError("Your own APIFY_API_TOKEN is missing.")

    if not actor_id:
        raise ValueError("Actor ID is required.")

    monthly_limit = int(os.getenv("APIFY_MONTHLY_LIMIT", "0"))

    # Reserve quota before contacting Apify.
    reserve_request("apify", monthly_limit)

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
        raise ValueError("Unexpected Apify response format.")

    return records
