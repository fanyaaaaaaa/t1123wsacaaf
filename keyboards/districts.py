from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

DISTRICTS = [
    "Центральный", "Западный", "Карасунский", "Прикубанский",
    "Юбилейный микрорайон", "Фестивальный микрорайон",
    "Гидростроителей", "Черёмушки", "Пашковский",
    "Музыкальный микрорайон"
]

def districts_keyboard():
    rows = [[InlineKeyboardButton(text=f"📍 {name}", callback_data=f"district:{name}")]
            for name in DISTRICTS]
    rows.append([InlineKeyboardButton(text="⬅️ Главное меню", callback_data="home")])
    return InlineKeyboardMarkup(inline_keyboard=rows)
