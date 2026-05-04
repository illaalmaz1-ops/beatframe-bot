from aiogram import Router, types
from db import get_stats

router = Router()

@router.message(lambda message: message.text == "👤 Профиль")
async def profile(message: types.Message):
    stats = await get_stats(message.from_user.id)

    if not stats:
        await message.answer("Ошибка, напиши /start")
        return

    referrals, generations = stats

    text = (
        f"👤 Твой профиль\n\n"
        f"👥 Рефералы: {referrals}\n"
        f"🎁 Генерации: {generations}"
    )

    await message.answer(text)