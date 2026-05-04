from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🎨 Создать сниппет")],
        [KeyboardButton(text="👤 Профиль")],
        [KeyboardButton(text="🎁 Бесплатные генерации")]
    ],
    resize_keyboard=True
)