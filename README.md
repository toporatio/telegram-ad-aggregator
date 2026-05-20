# Telegram Ad Aggregator

Python-скрипт для агрегации объявлений и автоматической отправки в Telegram-канал.

На текущем этапе используются **мок-данные** — на следующем этапе функция `fetch_ads()` будет заменена реальным парсером (например, Avito).

## Архитектура

```
src/
├── config.py      # Загрузка конфигурации из .env
├── database.py    # SQLite: отслеживание отправленных объявлений
├── mock_data.py   # Заглушка с тестовыми данными (заменить на парсер)
├── formatter.py   # Форматирование сообщений в HTML для Telegram
├── sender.py      # Отправка сообщений через aiogram
└── main.py        # Точка входа: оркестрация всех модулей
```

## Быстрый старт

```bash
# 1. Клонируем и переходим в проект
git clone https://github.com/toporatio/telegram-ad-aggregator.git
cd telegram-ad-aggregator

# 2. Создаём виртуальное окружение
python3 -m venv venv
source venv/bin/activate

# 3. Устанавливаем зависимости
pip install -r requirements.txt

# 4. Настраиваем переменные окружения
cp .env.example .env
# Отредактируйте .env — укажите TELEGRAM_BOT_TOKEN и TELEGRAM_CHANNEL_ID

# 5. Запускаем
python -m src.main
```

## Переменные окружения

| Переменная            | Описание                                      | По умолчанию |
|-----------------------|-----------------------------------------------|--------------|
| `TELEGRAM_BOT_TOKEN`  | Токен бота от @BotFather                       | —            |
| `TELEGRAM_CHANNEL_ID` | ID канала (`@my_channel` или `-100...`)        | —            |
| `DATABASE_PATH`       | Путь к файлу SQLite                            | `ads.db`     |

## Деплой (systemd + timer)

```bash
# Копируем проект
sudo cp -r . /opt/telegram-ad-aggregator
cd /opt/telegram-ad-aggregator
sudo python3 -m venv venv
sudo venv/bin/pip install -r requirements.txt
sudo cp .env.example .env
# Отредактируйте /opt/telegram-ad-aggregator/.env

# Устанавливаем systemd-юниты
sudo cp deploy/telegram-ad-aggregator.service /etc/systemd/system/
sudo cp deploy/telegram-ad-aggregator.timer   /etc/systemd/system/

sudo systemctl daemon-reload
sudo systemctl enable --now telegram-ad-aggregator.timer
```

Таймер запускает скрипт **ежедневно в 09:00**.

### Альтернатива: cron

```bash
# Добавить в crontab:
0 9 * * * /opt/telegram-ad-aggregator/deploy/run.sh >> /var/log/telegram-ads.log 2>&1
```

## Как заменить мок-данные на реальный парсер

1. Создайте новый модуль `src/parsers/avito.py` с функцией `fetch_ads() -> List[Dict[str, str]]`.
2. Каждый словарь должен содержать поля: `id`, `title`, `price`, `url`, `description`, `source`.
3. В `src/main.py` замените импорт:
   ```python
   # Было:
   from src.mock_data import fetch_ads
   # Стало:
   from src.parsers.avito import fetch_ads
   ```

## Лицензия

MIT
