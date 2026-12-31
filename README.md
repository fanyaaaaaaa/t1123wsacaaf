# TABACCO Info Bot — информационная версия

Telegram-бот на Python, aiogram 3 и SQLite. Включает справочник брендов/вариантов,
список районов Краснодара, пользовательскую настройку района и объявления администратора.

**В этой версии нет корзины, оформления заказа, оплаты, приёма адресов или доставки.**

## Требования
- Python 3.10+
- Telegram-бот, созданный через @BotFather

## Установка (Windows PowerShell)
```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Откройте `.env` и заполните:
- `BOT_TOKEN` — токен от @BotFather
- `ADMIN_ID` — ваш числовой Telegram ID
- `DB_PATH` — можно оставить `bot.sqlite3`

Узнать свой Telegram ID можно через любого надёжного бота-показывателя ID.
Не публикуйте токен и не отправляйте его посторонним.

## Запуск
```powershell
python bot.py
```

## Команды
- `/start` — главное меню
- `/admin` — справка администратора
- `/stats` — количество пользователей и сохранённых районов (только администратор)
- `/setnotice Текст` — изменить объявление (только администратор)

## Структура
- `handlers/` — обработчики команд и кнопок
- `keyboards/` — inline-клавиатуры
- `database/db.py` — SQLite и операции с данными
- `config.py` — настройки из `.env`

## Важно
Не добавляйте в `.env` в репозиторий GitHub.
