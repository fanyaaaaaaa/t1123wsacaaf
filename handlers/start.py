from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from database.db import save_user
from keyboards.main import main_menu, back_menu

router = Router()

@router.message(CommandStart())
async def start(message: Message):
    u = message.from_user
    await save_user(u.id, u.username, u.first_name)
    await message.answer(
        "👋 <b>Добро пожаловать!</b>\n\n"
        "Это информационный бот. Здесь доступны справочные материалы, "
        "информация о районах Краснодара и объявления.\n\n"
        "<i>Бот не принимает заказы, оплату и не организует доставку.</i>",
        reply_markup=main_menu()
    )

@router.callback_query(F.data == "home")
async def home(call: CallbackQuery):
    await call.message.edit_text("🏠 <b>Главное меню</b>\nВыберите раздел:", reply_markup=main_menu())
    await call.answer()

@router.callback_query(F.data == "about")
async def about(call: CallbackQuery):
    await call.message.edit_text(
        "ℹ️ <b>О боте</b>\n\n"
        "Информационный справочник. Не является магазином и не оформляет "
        "покупки, платежи или доставку.\n\n"
        "Соблюдайте действующее законодательство и возрастные ограничения.",
        reply_markup=back_menu()
    )
    await call.answer()
