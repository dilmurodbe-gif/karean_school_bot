import asyncio

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from config import BOT_TOKEN
from database import init_db

from handlers.ai_teacher import router as ai_teacher_router
from handlers.letters import router as letters_router
from handlers.daily_grammar import router as daily_grammar_router
from handlers.admin_daily_grammar import (
    router as admin_daily_grammar_router
)
from handlers.grammar import router as grammar_router
from handlers.podcast import router as podcast_router
from handlers.books import router as books_router

from handlers import (
    start,
    ordinary,
    premium,
    payment,
    admin
)


async def main():

    # DATABASE
    init_db()

    # TOKEN
    if not BOT_TOKEN:
        raise ValueError(
            "BOT_TOKEN topilmadi. .env faylini tekshiring!"
        )

    # BOT
    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(
            parse_mode=ParseMode.HTML
        )
    )

    # DISPATCHER
    dp = Dispatcher()

    # ========================================================
    # ROUTERS
    # ========================================================

    dp.include_router(start.router)

    # Kitoblar — AVVAL
    dp.include_router(books_router)

    # AI Teacher
    dp.include_router(ai_teacher_router)

    # Asosiy routerlar
    dp.include_router(ordinary.router)
    dp.include_router(premium.router)
    dp.include_router(payment.router)
    dp.include_router(admin.router)

    # Darslar
    dp.include_router(letters_router)
    dp.include_router(daily_grammar_router)
    dp.include_router(admin_daily_grammar_router)
    dp.include_router(grammar_router)

    # Podcast
    dp.include_router(podcast_router)

    print("🤖 Korean School Bot ishga tushdi!")

    await dp.start_polling(
        bot,
        allowed_updates=dp.resolve_used_update_types()
    )


if __name__ == "__main__":
    asyncio.run(main())