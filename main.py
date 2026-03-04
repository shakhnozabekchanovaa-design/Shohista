import asyncio
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from config import token
from handlers.start import router as start_router
from handlers.download import router as download_router

async def main():
    bot = Bot(token=token)
    dp = Dispatcher(storage=MemoryStorage())

    dp.include_router(start_router)
    dp.include_router(download_router)

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
    