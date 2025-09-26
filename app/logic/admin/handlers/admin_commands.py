from aiogram.types import Message

async def show_admin_menu(msg: Message):
    from app.core.configs.configs import (
        ADMINS_IDS, SEO_ADMIN, SUPPORT_ID, PAYMENT_NOTIFY_ADMIN, EXTRA_CHARGE, EXTRA_COMMISSION_PERCENT, MINIMAL_COMMISSION,
        MINIMAL_TRANSACTION_AMOUNT
    )
    text = (
        '<b>🌐 Админ панель</b>\n\n'
        
        '<b>→ Управление администраторами\n\n</b>'
        
        f'<b>Айди главного администратора — {SEO_ADMIN}</b>\n\n'
        
        '•<code> /admins add/remove "user_id"</code>: \n'
        'Добавить/убрать пользователю права администратора. "user_id" — телеграм айди пользователя.\n'
        f'<u>Сейчас: {ADMINS_IDS}</u>\n\n'
        
        '•<code> /set_support "user_id"</code>: \n'
        'Назначить пользователя чатом поддержки. "user_id" — телеграм айди пользователя.\n'
        f'<u>Сейчас: {SUPPORT_ID}</u>\n\n'
        
        '•<code> /paynotify add/remove "user_id"</code>: \n'
        'Добавить/убрать уведомления пользователю о оплатах выкупа. "user_id" — телеграм айди пользователя.\n'
        f'<u>Сейчас: {PAYMENT_NOTIFY_ADMIN}</u>\n\n'
        
        '<b>→ Управление экономикой\n\n</b>'
        
        '•<code> /set_EX "значение"</code>: \n'
        'Установить значение надбавки к курсу. "значение" — надбавка к курсу в ₽, формат 1; 1.5\n'
        f'<u>Сейчас: {EXTRA_CHARGE} ₽</u>\n\n'

        '•<code> /set_ECOM "значение"</code>: \n'
        'Установить значение комиссии при оплате выкупа. "значение" — комиссия при оплате выкупа, формат 0.07 (7%); 0.1 (10%)\n'
        f'<u>Сейчас: {EXTRA_COMMISSION_PERCENT} ({int(EXTRA_COMMISSION_PERCENT * 100)}%)</u>\n\n'
        
        '•<code> /set_MINCOM "значение"</code>: \n'
        'Установить минимальное значение коммиссии при оплате выкупа.\n'
        '"значение" — минимальное значение коммиссии в $, формат 23; 23.5\n'
        f'<u>Сейчас: {MINIMAL_COMMISSION} $</u>\n\n'

        '•<code> /set_MINTA "значение"</code>: \n'
        'Установить минимальное значение пополнения. "значение" — минимальное значение пополнения в ₽, формат 10; 10.5\n'
        f'<u>Сейчас: {MINIMAL_TRANSACTION_AMOUNT} ₽</u>\n\n'
        
        '<b>→ Управление статусами (временно)\n\n</b>'
        
        '<code>/upd_pack_status "айди посылки" "статус"</code>:\n'
        "<b>Возможные статусы:</b>\n"
        "0: <i>Зарегистрирована</i>\n"
        "1: <i>Получен в промежуточной точке</i>\n"
        "2: <i>Отправлен к Вам</i>"
    )
    await msg.answer(
        text=text
    )

async def admins_handler(msg: Message, action, target_id):
    from app.core.configs.configs import ADMINS_IDS
    async def check_command(action, target_id):
        try:
            target_id = int(target_id)
        except:
            await msg.answer(
                text=(
                    "<b>❗ Проверьте user_id на корректность!</b>\n"
                    "Попробуйте снова."
                )
            )
            return False

        action = action.upper()
        actions = ["ADD", "REMOVE"]
        if action not in actions:
            await msg.answer(
                text=(
                    "<b>❗ Ваша команда не содержит add или remove!</b>\n"
                    "Попробуйте снова."
                )
            )
            return False

        return True

    if not await check_command(action, target_id):
        return

    admins = ADMINS_IDS.copy()
    action = action.upper()

    if action == "ADD":
        if target_id in admins:
            await msg.answer("<b>❗ Этот пользователь уже является администратором.</b>")
            return None
        admins.append(target_id)
    elif action == "REMOVE":
        if target_id not in admins:
            await msg.answer("<b>❗ Этот пользователь не является администратором.</b>")
            return None
        admins.remove(target_id)

    return admins

async def paynotify_handler(msg: Message, action, target_id):
    from app.core.configs.configs import PAYMENT_NOTIFY_ADMIN
    async def check_command(action, target_id):
        try:
            target_id = int(target_id)
        except:
            await msg.answer(
                text=(
                    "<b>❗ Проверьте user_id на корректность!</b>\n"
                    "Попробуйте снова."
                )
            )
            return False

        action = action.upper()
        actions = ["ADD", "REMOVE"]
        if action not in actions:
            await msg.answer(
                text=(
                    "<b>❗ Ваша команда не содержит add или remove!</b>\n"
                    "Попробуйте снова."
                )
            )
            return False

        return True

    if not await check_command(action, target_id):
        return

    admins = PAYMENT_NOTIFY_ADMIN.copy()
    action = action.upper()

    if action == "ADD":
        if target_id in admins:
            await msg.answer("<b>❗ Этот пользователь уже есть в списке.</b>")
            return None
        admins.append(target_id)
    elif action == "REMOVE":
        if target_id not in admins:
            await msg.answer("<b>❗ Этого пользователя нет списке.</b>")
            return None
        admins.remove(target_id)

    return admins