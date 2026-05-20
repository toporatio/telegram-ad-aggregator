"""Format advertisement dicts into Telegram-ready HTML messages."""

from typing import Dict


def format_ad(ad: Dict[str, str]) -> str:
    """Build an HTML message for a single advertisement.

    Uses Telegram-supported HTML tags:
    <b> for bold, <a href="..."> for clickable links, <i> for italic.
    """
    return (
        f'<b>{ad["title"]}</b>\n'
        f'<b>Цена:</b> {ad["price"]}\n'
        f'<i>{ad["description"]}</i>\n\n'
        f'<b>Источник:</b> {ad["source"]}\n'
        f'<a href="{ad["url"]}">Открыть объявление</a>'
    )
