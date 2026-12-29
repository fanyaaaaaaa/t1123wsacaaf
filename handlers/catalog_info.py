from aiogram import Router, F
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from keyboards.main import back_menu

router = Router()

BRANDS = {
    "Chapman": ["Red", "Blue", "Gold", "Green", "Brown"],
    "Marlboro": ["Red", "Gold", "Blue", "Silver", "White"],
    "Parliament": ["Red", "Blue", "Aqua Blue", "Silver Blue", "Night Blue"],
    "Winston": ["Red", "Blue", "Silver", "White", "Classic"],
    "Kent": ["Red", "Blue", "Silver", "White", "Black"],
    "Camel": ["Yellow", "Blue", "Red", "Silver", "Black"],
    "Philip Morris": ["Red", "Blue", "Gold", "Silver", "White"],
    "LD": ["Red", "Blue", "Silver", "Gold", "White"],
    "Rothmans": ["Red", "Blue", "Silver", "Gold", "White"],
    "Chesterfield": ["Red", "Blue", "Silver", "Gold", "Original"],
    "Bond Street": ["Red", "Blue", "Silver", "Gold", "White"],
    "Dunhill": ["Red", "Blue", "Silver", "Gold", "White"],
    "Vogue": ["Blue", "Lilas", "Menthe"],
    "Glamour": ["Blue", "Pink", "Violet"],
}

def brands_keyboard():
    rows, row = [], []
    for brand in BRANDS:
        row.append(InlineKeyboardButton(text=brand, callback_data=f"brand:{brand}"))
        if len(row) == 2:
            rows.append(row)
            row = []
    if row:
        rows.append(row)
    rows.append([InlineKeyboardButton(text="⬅️ Главное меню", callback_data="home")])
    return InlineKeyboardMarkup(inline_keyboard=rows)

@router.callback_query(F.data == "catalog")
async def catalog(call: CallbackQuery):
    await call.message.edit_text(
        "📚 <b>Информационный справочник брендов</b>\n"
        "Выберите бренд, чтобы посмотреть названия вариантов из предоставленного списка.\n\n"
        "<i>Это не предложение о продаже и не каталог для оформления заказа.</i>",
        reply_markup=brands_keyboard()
    )
    await call.answer()

@router.callback_query(F.data.startswith("brand:"))
async def brand_info(call: CallbackQuery):
    brand = call.data.split(":", 1)[1]
    variants = BRANDS.get(brand)
    if variants is None:
        await call.answer("Бренд не найден", show_alert=True)
        return
    text = f"📖 <b>{brand}</b>\n\nУказанные варианты:\n" + "\n".join(f"• {v}" for v in variants)
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⬅️ К брендам", callback_data="catalog")],
        [InlineKeyboardButton(text="🏠 Главное меню", callback_data="home")]
    ])
    await call.message.edit_text(text, reply_markup=kb)
    await call.answer()
