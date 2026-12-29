from aiogram import Router, F
from aiogram.types import CallbackQuery
from database.db import get_notice
from keyboards.main import back_menu

router = Router()

@router.callback_query(F.data == "notice")
async def notice(call: CallbackQuery):
    value = await get_notice()
    await call.message.edit_text(f"📢 <b>Объявления</b>\n\n{value}", reply_markup=back_menu())
    await call.answer()
