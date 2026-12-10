
from src.data.platform_config import PLATFORM_CONFIG
from src.data.apify_collector import collect_from_apify
from src.data.social_normalizer import process_social_records


def collect_platform_data(
    platform,
    ticker,
    actor_input,
    allow_run=False
):
    config = PLATFORM_CONFIG.get(platform)

    if config is None:
        raise ValueError(f"Unknown platform: {platform}")

    if not config["enabled"]:
        raise PermissionError(
            f"{platform} is disabled."
        )

    records = collect_from_apify(
        actor_id=config["actor_id"],
        actor_input=actor_input,
        allow_run=allow_run
    )

    return process_social_records(
        records,
        ticker=ticker,
        source=platform
    )
