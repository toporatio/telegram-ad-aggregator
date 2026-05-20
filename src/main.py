"""Main entry-point: fetch ads, filter new ones, format and send to Telegram."""

import asyncio
import logging
import sys

from src.config import Config
from src.database import Database
from src.formatter import format_ad
from src.mock_data import fetch_ads
from src.sender import TelegramSender

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


async def run() -> None:
    config = Config.from_env()
    db = Database(config.database_path)
    sender = TelegramSender(config.telegram_bot_token, config.telegram_channel_id)

    try:
        ads = fetch_ads()
        logger.info("Fetched %d ads from source", len(ads))

        new_ids = db.filter_new([ad["id"] for ad in ads])
        new_ads = [ad for ad in ads if ad["id"] in new_ids]
        logger.info("New ads to send: %d", len(new_ads))

        if not new_ads:
            logger.info("No new ads — nothing to send")
            return

        messages = [format_ad(ad) for ad in new_ads]
        sent = await sender.send_many(messages)
        logger.info("Sent %d / %d messages", sent, len(messages))

        for ad in new_ads:
            db.mark_sent(ad["id"])

    finally:
        await sender.close()
        db.close()


def main() -> None:
    try:
        asyncio.run(run())
    except Exception:
        logger.exception("Unhandled error")
        sys.exit(1)


if __name__ == "__main__":
    main()
