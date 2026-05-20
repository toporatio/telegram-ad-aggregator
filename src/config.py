"""Application configuration loaded from environment variables."""

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

# Load .env from project root
_env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(_env_path)


@dataclass(frozen=True)
class Config:
    telegram_bot_token: str
    telegram_channel_id: str
    database_path: str

    @classmethod
    def from_env(cls) -> "Config":
        token = os.getenv("TELEGRAM_BOT_TOKEN")
        channel_id = os.getenv("TELEGRAM_CHANNEL_ID")
        db_path = os.getenv("DATABASE_PATH", "ads.db")

        if not token:
            raise ValueError("TELEGRAM_BOT_TOKEN is not set")
        if not channel_id:
            raise ValueError("TELEGRAM_CHANNEL_ID is not set")

        return cls(
            telegram_bot_token=token,
            telegram_channel_id=channel_id,
            database_path=db_path,
        )
