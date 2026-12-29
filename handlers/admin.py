from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from config import ADMIN_ID
from database.db import get_stats, set_notice

router = Router()

def is_admin(message: Message) -> bool:
    return bool(ADMIN_ID) and message.from_user and message.from_user.id == ADMIN_ID

@router.message(Command("admin"))
async def admin_help(message: Message):
    if not is_admin(message):
        await message.answer("⛔ Нет доступа.")
        return
    await message.answer(
        "🛠 <b>Панель администратора</b>\n\n"
        "/stats — статистика пользователей\n"
        "/setnotice текст — установить объявление"
    )

@router.message(Command("stats"))
async def stats(message: Message):
    if not is_admin(message):
        await message.answer("⛔ Нет доступа.")
        return
    users, districts = await get_stats()
    details = "\n".join(f"• {name}: {count}" for name, count in districts) or "Пока нет сохранённых районов."
    await message.answer(f"📊 <b>Статистика</b>\nПользователей: {users}\n\n<b>Районы:</b>\n{details}")

@router.message(Command("setnotice"))
async def setnotice(message: Message):
    if not is_admin(message):
        await message.answer("⛔ Нет доступа.")
        return
    notice = (message.text or "").partition(" ")[2].strip()
    if not notice:
        await message.answer("Использование: /setnotice текст объявления")
        return
    if len(notice) > 1500:
        await message.answer("Объявление слишком длинное (максимум 1500 символов).")
        return
    await set_notice(notice)
    await message.answer("✅ Объявление обновлено.")
