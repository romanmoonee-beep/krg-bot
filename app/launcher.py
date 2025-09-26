import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import logging
logger = logging.getLogger(__name__)

import asyncio
from aiogram import Dispatcher

from app.core.app_init import app_init
from app.logic.client.client_router import client_router
from app.logic.admin.admin_router import admin_router
# from app.logic.handlers.admin.admin_router import admin_router
# import app.logic.handlers.menu.menu

from app.core.bot import bot
# from app.core.CRON_tasks import schedule_daily

dp = Dispatcher()

async def main():
    try:
        dp.include_router(client_router)
        dp.include_router(admin_router)
        # dp.include_router(admin_router)
        # asyncio.create_task(schedule_daily())
        await app_init()
        await dp.start_polling(bot)
    except (KeyboardInterrupt, SystemExit):
        logger.info("Бот остановлен!")
    finally:
        await bot.session.close()


if __name__ == '__main__':
    try:
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.StreamHandler()
            ]
        )
        # logging.getLogger("aiogram.event").setLevel(logging.WARNING)
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Работа завершена.")