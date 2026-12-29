from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def main_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📚 Информационный каталог", callback_data="catalog")],
        [InlineKeyboardButton(text="📍 Районы Краснодара", callback_data="districts")],
        [InlineKeyboardButton(text="📢 Объявления", callback_data="notice")],
        [InlineKeyboardButton(text="ℹ️ О боте", callback_data="about")],
    ])

def back_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⬅️ Главное меню", callback_data="home")]
    ])
