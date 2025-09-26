import gspread
from google.oauth2.service_account import Credentials

DB_CONFIG = {
    'host': 'your_host',
    'database': 'your_db',
    'user': 'your_user',
    'password': 'your_password'
}

# Укажите путь к вашему скачанному JSON-ключу
SCOPES = ['https://www.googleapis.com/auth/spreadsheets', 'https://www.googleapis.com/auth/drive']
CREDENTIALS_FILE = 'path/to/your/credentials.json'
SPREADSHEET_ID = 'your_spreadsheet_id'  # ID вашей таблицы (можно взять из её URL)

def get_sheet_client():
    """Аутентифицируется в Google API и возвращает клиент"""
    creds = Credentials.from_service_account_file(CREDENTIALS_FILE, scopes=SCOPES)
    client = gspread.authorize(creds)
    return client

def update_users_sheet():
    """Пример: Обновляет лист с пользователями"""
    # 1. Подключаемся к БД и получаем данные
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, username, first_name, phone_number, registered_at FROM users;")
    users = cur.fetchall()
    cur.close()
    conn.close()

    # 2. Подготовка данных для записи
    # Создаем заголовки
    headers = ['ID', 'Username', 'First Name', 'Phone', 'Registered At']
    # Конвертируем каждую строку из БД в список (строки должны быть в том же порядке, что и в SELECT)
    values = [list(user) for user in users]
    # Объединяем заголовки и данные
    data_to_update = [headers] + values

    # 3. Подключаемся к Google Таблице и записываем данные
    client = get_sheet_client()
    spreadsheet = client.open_by_key(SPREADSHEET_ID)

    # Пытаемся открыть лист "Users", если его нет - создаем
    try:
        worksheet = spreadsheet.worksheet("Users")
    except gspread.exceptions.WorksheetNotFound:
        worksheet = spreadsheet.add_worksheet(title="Users", rows="1000", cols="20")

    # Очищаем существующие данные и записываем новые
    worksheet.clear()
    worksheet.update('A1', data_to_update)

    print("Users sheet updated successfully!")

# Добавьте аналогичные функции для других сущностей:
# update_parcels_sheet(), update_payments_sheet() и т.д.

# Можно сделать главную функцию для обновления всех данных сразу
def update_all_sheets():
    update_users_sheet()
    # update_parcels_sheet()
    # update_payments_sheet()
    # ... и т.д.

# Вызов функции, например, по команде в боте
# from telegram.ext import CommandHandler
# def update_sheets_command(update, context):
#     update_all_sheets()
#     update.message.reply_text("Данные успешно обновлены в таблице!")
# application.add_handler(CommandHandler('update_sheets', update_sheets_command))