"""SQLite storage for tracking sent ad IDs."""

import sqlite3
from typing import List


class Database:
    """Manages a local SQLite database of already-sent advertisement IDs."""

    def __init__(self, db_path: str) -> None:
        self._conn = sqlite3.connect(db_path)
        self._create_table()

    def _create_table(self) -> None:
        self._conn.execute(
            """
            CREATE TABLE IF NOT EXISTS sent_ads (
                ad_id TEXT PRIMARY KEY,
                sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        self._conn.commit()

    def is_sent(self, ad_id: str) -> bool:
        cursor = self._conn.execute(
            "SELECT 1 FROM sent_ads WHERE ad_id = ?", (ad_id,)
        )
        return cursor.fetchone() is not None

    def mark_sent(self, ad_id: str) -> None:
        self._conn.execute(
            "INSERT OR IGNORE INTO sent_ads (ad_id) VALUES (?)", (ad_id,)
        )
        self._conn.commit()

    def filter_new(self, ad_ids: List[str]) -> List[str]:
        """Return only IDs that have NOT been sent yet."""
        return [ad_id for ad_id in ad_ids if not self.is_sent(ad_id)]

    def close(self) -> None:
        self._conn.close()
