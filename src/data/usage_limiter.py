
import json
import os
import tempfile
import threading

from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo


IST = ZoneInfo("Asia/Kolkata")

PROJECT_ROOT = Path(__file__).resolve().parents[2]
USAGE_FILE = PROJECT_ROOT / "data" / "private" / "api_usage.json"

# Prevent simultaneous updates within this Python process.
LOCK = threading.RLock()


class QuotaExceededError(Exception):
    pass


def current_month():
    return datetime.now(IST).strftime("%Y-%m")


def next_reset_date():
    now = datetime.now(IST)

    if now.month == 12:
        year, month = now.year + 1, 1
    else:
        year, month = now.year, now.month + 1

    return datetime(year, month, 1, tzinfo=IST)


def load_usage():
    if not USAGE_FILE.exists():
        return {}

    try:
        with USAGE_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError("Invalid usage file format")

        return data

    except (json.JSONDecodeError, OSError) as error:
        raise RuntimeError(
            "Usage history could not be read. "
            "Live requests are blocked for safety."
        ) from error


def save_usage(data):
    USAGE_FILE.parent.mkdir(parents=True, exist_ok=True)

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=USAGE_FILE.parent,
            delete=False
        ) as file:
            json.dump(data, file, indent=4)
            temp_path = Path(file.name)

        os.replace(temp_path, USAGE_FILE)

    finally:
        if temp_path and temp_path.exists():
            temp_path.unlink()


def get_usage(service, monthly_limit):
    if monthly_limit < 0:
        raise ValueError("Monthly limit cannot be negative")

    with LOCK:
        data = load_usage()
        month = current_month()

        record = data.get(service, {})

        used = (
            record.get("used", 0)
            if record.get("month") == month
            else 0
        )

        return {
            "service": service,
            "month": month,
            "limit": monthly_limit,
            "used": used,
            "remaining": max(0, monthly_limit - used),
            "reset_date": next_reset_date().isoformat()
        }


def reserve_request(service, monthly_limit):
    if monthly_limit < 0:
        raise ValueError("Monthly limit cannot be negative")

    with LOCK:
        data = load_usage()
        month = current_month()

        record = data.get(service, {})

        used = (
            record.get("used", 0)
            if record.get("month") == month
            else 0
        )

        if used >= monthly_limit:
            raise QuotaExceededError(
                f"{service} monthly quota exhausted. "
                f"Used: {used}/{monthly_limit}. "
                f"Next reset: {next_reset_date().date()}."
            )

        # Reserve the request BEFORE contacting the provider.
        data[service] = {
            "month": month,
            "used": used + 1
        }

        save_usage(data)

        return get_usage(service, monthly_limit)
