"""Telegram message sender using aiogram."""

import asyncio
import logging
from typing import List

from aiogram import Bot

logger = logging.getLogger(__name__)


class TelegramSender:
    """Sends HTML-formatted messages to a Telegram channel."""

    # Telegram rate-limit: ~30 messages per second for bots,
    # but we stay conservative with a 1-second delay between messages.
    SEND_DELAY_SECONDS = 1.0

    def __init__(self, token: str, channel_id: str) -> None:
        self._bot = Bot(token=token)
        self._channel_id = channel_id

    async def send_message(self, html_text: str) -> bool:
        """Send a single HTML message. Returns True on success."""
        try:
            await self._bot.send_message(
                chat_id=self._channel_id,
                text=html_text,
                parse_mode="HTML",
                disable_web_page_preview=True,
            )
            return True
        except Exception:
            logger.exception("Failed to send message to channel %s", self._channel_id)
            return False

    async def send_many(self, messages: List[str]) -> int:
        """Send multiple messages with a delay. Returns count of successfully sent."""
        sent = 0
        for msg in messages:
            if await self.send_message(msg):
                sent += 1
            await asyncio.sleep(self.SEND_DELAY_SECONDS)
        return sent

    async def close(self) -> None:
        await self._bot.session.close()
