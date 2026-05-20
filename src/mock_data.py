"""Mock data generator — will be replaced with a real parser (e.g. Avito) later."""

from typing import Dict, List


def fetch_ads() -> List[Dict[str, str]]:
    """Return a list of fake advertisements for testing.

    Each dict contains: id, title, price, url, description, source.
    Replace this function with a real scraper on the next stage.
    """
    return [
        {
            "id": "vac-001",
            "title": "Python-разработчик (удалённо)",
            "price": "от 200 000 руб.",
            "url": "https://example.com/vacancy/001",
            "description": "Требуется Python-разработчик с опытом FastAPI и asyncio.",
            "source": "HeadHunter",
        },
        {
            "id": "vac-002",
            "title": "DevOps-инженер",
            "price": "180 000 – 250 000 руб.",
            "url": "https://example.com/vacancy/002",
            "description": "Настройка CI/CD, Kubernetes, мониторинг Zabbix/Grafana.",
            "source": "HeadHunter",
        },
        {
            "id": "lot-001",
            "title": "Гараж 24 м², ГСК «Восток»",
            "price": "350 000 руб.",
            "url": "https://example.com/lot/001",
            "description": "Кирпичный гараж, смотровая яма, электричество.",
            "source": "Avito",
        },
        {
            "id": "lot-002",
            "title": "Гараж 18 м², ул. Промышленная",
            "price": "280 000 руб.",
            "url": "https://example.com/lot/002",
            "description": "Металлический гараж, охраняемая территория.",
            "source": "Avito",
        },
    ]
