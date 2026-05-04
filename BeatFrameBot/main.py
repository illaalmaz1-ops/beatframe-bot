import asyncio
from aiogram import Bot, Dispatcher
from config import TOKEN
from db import init_db

from handlers.start import router as start_router

bot = Bot(token="8719042377:AAFlcaLBhcZEVvwLt9Wo3Bg7dTRwl44kGGE")
dp = Dispatcher()

dp.include_router(start_router)
from handlers.menu import router as menu_router
dp.include_router(menu_router)
async def main():
    await init_db()
    print("Bot started")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())