import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage
from config import BOT_TOKEN
from database.db import init_db
from handlers.start import router as start_router
from handlers.catalog_info import router as catalog_router
from handlers.districts import router as districts_router
from handlers.admin import router as admin_router
from handlers.notices import router as notice_router

async def main():
    if not BOT_TOKEN:
        raise RuntimeError("Укажите BOT_TOKEN в файле .env")
    await init_db()
    bot = Bot(BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher(storage=MemoryStorage())
    dp.include_routers(start_router, catalog_router, districts_router, notice_router, admin_router)
    logging.basicConfig(level=logging.INFO)
    logging.info("Информационный бот запущен")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
