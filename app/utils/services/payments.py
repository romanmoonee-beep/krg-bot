from app.core.database.database_router import add_table_data, get_table_data, update_table_data

from app.utils.api.exchange_rate import get_usdt_to_rub_rate
from app.utils.api.payment_systems.cryptobot_payment import create_cb_invoice

async def add_payment_to_db(payment_data):
    payment_id = await add_table_data(4, payment_data)
    return payment_id

async def calculating_balance(user_id):
    user_payments = await get_table_data(4, "creator_user_id", user_id)
    user_expenses = await get_table_data(5, "creator_user_id", user_id)

    payments_amount = 0
    if user_payments:
        for payment in user_payments:
            payments_amount += payment["transaction_amount"]

    expenses_amount = 0
    if user_expenses:
        for expense in user_expenses:
            expenses_amount += expense["transaction_amount"]

    user_balance = round(payments_amount - expenses_amount, 2)

    exchange_rate = get_usdt_to_rub_rate()
    user_dollar_balance = round(user_balance / exchange_rate, 2)

    await update_table_data(
        0, "balance", user_balance, True, "user_id", user_id
    )

    return [user_balance, user_dollar_balance]

async def create_cryptobot_payment(payment_amount, user_id):
    invoice = await create_cb_invoice(payment_amount)

    payment_data = {
        "creator_user_id": user_id,
        "invoice_id": str(invoice["invoice_id"]),
        "hash": str(invoice["hash"]),
        "transaction_amount": payment_amount,
        "dollar_transactions_amount": invoice["amount"],
        "payment_system": "CryptoBot"
    }

    payment_id = await add_payment_to_db(payment_data)

    payment_link = invoice["pay_url"]
    invoice_id = invoice["invoice_id"]
    return [payment_id, payment_link, invoice_id]