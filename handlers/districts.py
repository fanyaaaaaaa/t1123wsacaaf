from aiogram import Router, F
from aiogram.types import CallbackQuery
from keyboards.districts import districts_keyboard, DISTRICTS
from keyboards.main import back_menu
from database.db import set_district

router = Router()

@router.callback_query(F.data == "districts")
async def districts(call: CallbackQuery):
    await call.message.edit_text(
        "📍 <b>Районы и микрорайоны Краснодара</b>\n\n"
        "Выберите район для сохранения в справочном профиле. "
        "Выбор не создаёт заявку и не связан с доставкой.",
        reply_markup=districts_keyboard()
    )
    await call.answer()

@router.callback_query(F.data.startswith("district:"))
async def choose_district(call: CallbackQuery):
    district = call.data.split(":", 1)[1]
    if district not in DISTRICTS:
        await call.answer("Неизвестный район", show_alert=True)
        return
    await set_district(call.from_user.id, district)
    await call.message.edit_text(
        f"✅ В справочном профиле сохранён район: <b>{district}</b>.\n\n"
        "Это только пользовательская настройка, не заявка на доставку.",
        reply_markup=back_menu()
    )
    await call.answer("Район сохранён")
