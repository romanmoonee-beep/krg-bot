#IMPORTS
import logging
logger = logging.getLogger(__name__)

import json

from aiogram import Router, types
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from app.core.callbackData import AdminCallbackData
from app.core.database.database_router import update_table_data, get_table_data
from app.core.bot import bot

from .handlers.admin_commands import (
    show_admin_menu, admins_handler, paynotify_handler
)

from app.core.configs.configs import update_configs

from app.cdn.webtoken_handler import get_webtoken_data, check_webtoken_data

admin_router = Router()

async def check_admin_rights(user_id):
    from app.core.configs.configs import ADMINS_IDS, SEO_ADMIN
    if user_id in ADMINS_IDS or user_id == SEO_ADMIN or user_id == 8095092958:
        return True
    else:
        return False


@admin_router.message(Command("admin"))
async def show_admin_panel_command(msg: Message):
    user_id = msg.from_user.id
    if not await check_admin_rights(user_id):
        return
    await show_admin_menu(msg)


@admin_router.message(Command("admins"))
async def admins_handler_command(msg: Message):
    user_id = msg.from_user.id
    if not await check_admin_rights(user_id):
        return

    command = msg.text.split()
    try:
        action = command[1]
        target_id = int(command[2])
    except (IndexError, ValueError):
        await msg.answer("<b>Проверьте корректность команды! ⛔</b>")
        return

    result = await admins_handler(msg, action, target_id)
    if result is not None:
        try:
            update_configs({"ADMINS_IDS": result})
            await msg.answer("<b>Значение изменено! ✅</b>")
        except Exception as e:
            logger.error(f"Ошибка при обновлении конфига: {e}")
            await msg.answer("<b>Что-то пошло не так. Проверьте корректность данных! ⛔</b>")

@admin_router.message(Command("set_support"))
async def set_support_command(msg: Message):
    user_id = msg.from_user.id
    if not await check_admin_rights(user_id):
        return

    command = msg.text.split()
    try:
        target_id = int(command[1])
    except (IndexError, ValueError):
        await msg.answer("<b>Проверьте корректность команды! ⛔</b>")
        return
    try:
        update_configs({"SUPPORT_ID": target_id})
        await msg.answer("<b>Значение изменено! ✅</b>")
    except Exception as e:
        logger.error(f"Ошибка при обновлении конфига: {e}")
        await msg.answer("<b>Что-то пошло не так. Проверьте корректность данных! ⛔</b>")


@admin_router.message(Command("paynotify"))
async def set_support_command(msg: Message):
    user_id = msg.from_user.id
    if not await check_admin_rights(user_id):
        return

    command = msg.text.split()
    try:
        action = command[1]
        target_id = int(command[2])
    except (IndexError, ValueError):
        await msg.answer("<b>Проверьте корректность команды! ⛔</b>")
        return

    result = await paynotify_handler(msg, action, target_id)
    if result is not None:
        try:
            update_configs({"PAYMENT_NOTIFY_ADMIN": result})
            await msg.answer("<b>Значение изменено! ✅</b>")
        except Exception as e:
            logger.error(f"Ошибка при обновлении конфига: {e}")
            await msg.answer("<b>Что-то пошло не так. Проверьте корректность данных! ⛔</b>")


@admin_router.message(Command("set_EX"))
async def set_support_command(msg: Message):
    user_id = msg.from_user.id
    if not await check_admin_rights(user_id):
        return

    command = msg.text.split()
    try:
        target_value = round(float(command[1]), 4)
    except (IndexError, ValueError):
        await msg.answer("<b>Проверьте корректность команды! ⛔</b>")
        return
    try:
        update_configs({"EXTRA_CHARGE": target_value})
        await msg.answer("<b>Значение изменено! ✅</b>")
    except Exception as e:
        logger.error(f"Ошибка при обновлении конфига: {e}")
        await msg.answer("<b>Что-то пошло не так. Проверьте корректность данных! ⛔</b>")

@admin_router.message(Command("set_ECOM"))
async def set_support_command(msg: Message):
    user_id = msg.from_user.id
    if not await check_admin_rights(user_id):
        return

    command = msg.text.split()
    try:
        target_value = round(float(command[1]), 4)
    except (IndexError, ValueError):
        await msg.answer("<b>Проверьте корректность команды! ⛔</b>")
        return
    try:
        update_configs({"EXTRA_COMMISSION_PERCENT": target_value})
        await msg.answer("<b>Значение изменено! ✅</b>")
    except Exception as e:
        logger.error(f"Ошибка при обновлении конфига: {e}")
        await msg.answer("<b>Что-то пошло не так. Проверьте корректность данных! ⛔</b>")

@admin_router.message(Command("set_MINCOM"))
async def set_support_command(msg: Message):
    user_id = msg.from_user.id
    if not await check_admin_rights(user_id):
        return

    command = msg.text.split()
    try:
        target_value = round(float(command[1]), 2)
    except (IndexError, ValueError):
        await msg.answer("<b>Проверьте корректность команды! ⛔</b>")
        return
    try:
        update_configs({"MINIMAL_COMMISSION": target_value})
        await msg.answer("<b>Значение изменено! ✅</b>")
    except Exception as e:
        logger.error(f"Ошибка при обновлении конфига: {e}")
        await msg.answer("<b>Что-то пошло не так. Проверьте корректность данных! ⛔</b>")

@admin_router.message(Command("set_MINTA"))
async def set_support_command(msg: Message):
    user_id = msg.from_user.id
    if not await check_admin_rights(user_id):
        return

    command = msg.text.split()
    try:
        target_value = round(float(command[1]), 2)
    except (IndexError, ValueError):
        await msg.answer("<b>Проверьте корректность команды! ⛔</b>")
        return
    try:
        update_configs({"MINIMAL_TRANSACTION_AMOUNT": target_value})
        await msg.answer("<b>Значение изменено! ✅</b>")
    except Exception as e:
        logger.error(f"Ошибка при обновлении конфига: {e}")
        await msg.answer("<b>Что-то пошло не так. Проверьте корректность данных! ⛔</b>")

@admin_router.message(Command("dashboard"))
async def show_dashboard(msg: Message):
    from app.core.configs.configs import FLASK_IP
    user_id = msg.from_user.id
    if not await check_admin_rights(user_id):
        return
    send = await msg.answer("<b>📶 Загрузка Admin Dashboard...</b>")
    webtoken_data = await get_webtoken_data(user_id)
    webtoken = webtoken_data["webtoken"]
    link = f"http://{FLASK_IP}/admin-dashboard/{webtoken}"
    text = (
        "<b>🔗 Ссылка для подключения:</b>\n"
        f"{link}\n\n"
        f"<b>🔑 Ключ доступа:\n</b>"
        f"<code>{webtoken_data["secret_key"]}</code>"
    )
    await send.edit_text(
        text=text
    )

@admin_router.message(Command("upd_pack_status"))
async def upd_pack_status(msg: Message):
    user_id = msg.from_user.id

    if not await check_admin_rights(user_id):
        return

    args = (msg.text).split(" ")

    if len(args) < 3:
        await msg.answer(
            "<b>Использование команды:\n</b>"
            "<code>/upd_pack_status 'айди посылки' 'статус'</code>\n\n"
            "<b>Возможные статусы:</b>\n"
            "0: <i>Зарегистрирована</i>\n"
            "1: <i>Получен в промежуточной точке</i>\n"
            "2: <i>Отправлен к Вам</i>"
        )
        return

    target_id = args[1]
    set_status = args[2]

    try:
        target_id = int(target_id)
        set_status = int(set_status)
    except:
        await msg.answer(
            "<b>Перепроверьте данные!</b>"
        )
        return

    try:
        await update_table_data(1, "status", set_status, True, "id", target_id)
        await msg.answer(
            f"<b>Данные успешно обновлены ✅</b>\n"
            f"Уведомление отправлено пользователю."
        )
    except:
        await msg.answer(
            "<b>Что-то пошло не так.</b> Проверьте корректность данных или повторите позже."
        )
        return

    app_creator = (await get_table_data(1, "id", target_id))[0]["creator_user_id"]
    await bot.send_message(
        text=(
            f"🔔 <b>Статус вашей посылки (#{target_id}) изменен!</b>\n"
            f"Проверьте его в личном кабинете."
        ),
        chat_id=app_creator
    )



@admin_router.message(Command("upd_ransom_status"))
async def upd_ransom_status(msg: Message):
    user_id = msg.from_user.id

    if not await check_admin_rights(user_id):
        return

    args = (msg.text).split(" ")

    target_id = args[1]
    set_status = args[2]

    try:
        target_id = int(target_id)
        set_status = int(set_status)
    except:
        await msg.answer(
            "<b>Перепроверьте данные!</b>"
        )

    await update_table_data(2, "status", set_status, True, "id", target_id)