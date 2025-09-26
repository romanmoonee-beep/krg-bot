import logging
logger = logging.getLogger(__name__)

from .database.models import get_db_connection, create_tables

async def app_init():
    try:
        await db_init()
    except Exception as e:
        logger.info(f"❗ Ошибка запуска приложения: {e}!")

    logger.info("✅ Приложение запущенно успешно!")

async def db_init():
    try:
        conn = await get_db_connection()
    except Exception as e:
        logger.error(f"❗ Ошибка соединения с базой данных: {e}")
        return False

    logger.info("Соединение с базой данных открыто успешно")

    try:
        await create_tables(conn)
    except Exception as e:
        logger.error(f"❗Ошибка обработки таблиц базы данных: {e}")
        return False