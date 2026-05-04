from aiogram import Router, types, Bot, F
from aiogram.filters import CommandStart
from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)

from db import add_user, get_user, save_phone, check_sub
from keyboards.main import main_menu

router = Router()

CHANNEL_URL = "https://t.me/beatframechannel"


# ----------------- SUB BUTTONS -----------------
def sub_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="📢 Подписаться на канал",
            url=CHANNEL_URL
        )],
        [InlineKeyboardButton(
            text="✅ Я подписался",
            callback_data="check_sub"
        )]
    ])


# ----------------- CONTACT BUTTON -----------------
contact_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📱 Отправить контакт", request_contact=True)]
    ],
    resize_keyboard=True
)


# ----------------- START -----------------
@router.message(CommandStart())
async def start(message: types.Message, bot: Bot):

    # 🔴 CHECK SUBSCRIPTION
    if not await check_sub(bot, message.from_user.id):
        await message.answer(
            "❌ Подпишись на канал чтобы продолжить:",
            reply_markup=sub_kb()
        )
        return

    user = await get_user(message.from_user.id)

    if not user:
        await add_user(message.from_user.id, message.from_user.username)
        await message.answer("Отправь контакт 👇", reply_markup=contact_kb)
        return

    if user["phone"] is None:
        await message.answer("Отправь контакт 👇", reply_markup=contact_kb)
        return

    await message.answer("Главное меню 👇", reply_markup=main_menu)


# ----------------- CHECK BUTTON -----------------
@router.callback_query(F.data == "check_sub")
async def check_subscription(callback: types.CallbackQuery, bot: Bot):

    if await check_sub(bot, callback.from_user.id):

        await add_user(callback.from_user.id, callback.from_user.username)

        await callback.message.edit_text(
            "✅ Подписка подтверждена!\nТеперь отправь /start"
        )
    else:
        await callback.answer("❌ Ты не подписан", show_alert=True)


# ----------------- CONTACT -----------------
@router.message(lambda message: message.contact is not None)
async def contact_handler(message: types.Message):
    await save_phone(message.from_user.id, message.contact.phone_number)
    await message.answer("Контакт сохранён ✅", reply_markup=main_menu)