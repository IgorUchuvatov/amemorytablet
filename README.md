# Telegram Bot (webhook + polling)

Минимальный эхо-бот на `python-telegram-bot` с поддержкой webhook для Render/Railway и polling локально.

## Локально (Windows PowerShell)
```bash
pip install -r requirements.txt
$env:TELEGRAM_BOT_TOKEN="<ВАШ_ТОКЕН>"
python mmmm.py
```

## Переменные окружения
- TELEGRAM_BOT_TOKEN — токен бота (обязательно)
- WEBHOOK_URL — внешний URL сервиса (например Render/Railway), без завершающего `/`
- PORT — порт платформы (локально не задавайте)

## Render (free)
- Build: `pip install -r requirements.txt`
- Start: `python mmmm.py`
- Env: `TELEGRAM_BOT_TOKEN`, `WEBHOOK_URL` (Render URL). `PORT` проставится платформой.

## Railway (free)
- Variables: `TELEGRAM_BOT_TOKEN`, `WEBHOOK_URL` (домен Railway). `PORT` даётся автоматически.
- Start: `python mmmm.py`

Webhook включается, если заданы `WEBHOOK_URL` и `PORT`, иначе — polling.
