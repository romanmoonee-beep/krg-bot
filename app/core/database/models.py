import logging
logger = logging.getLogger(__name__)

import asyncpg

async def get_db_connection():
    from app.core.configs.configs import DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT
    return await asyncpg.connect(
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT
    )

tables = {
    "0": {
        "users_table":
            """
            id SERIAL,
            user_id BIGINT NOT NULL UNIQUE PRIMARY KEY,
            username TEXT NOT NULL,
            full_name TEXT NOT NULL,
            city TEXT NOT NULL,
            street TEXT NOT NULL,
            phone_number TEXT NOT NULL UNIQUE,
            balance NUMERIC (20, 2) DEFAULT 0,
            registration_datetime TIMESTAMP DEFAULT NOW()
            """
    },
    "1": {
        "packages_table":
            """
            id SERIAL PRIMARY KEY,
            creator_user_id BIGINT REFERENCES users_table(user_id) ON DELETE CASCADE,
            country TEXT DEFAULT NULL,
            track_number TEXT NOT NULL,
            name TEXT NOT NULL,
            quantity INT NOT NULL,
            weight NUMERIC (20, 2) NOT NULL,
            cost NUMERIC(20, 2) DEFAULT NULL,
            status INT DEFAULT 0,
            creation_datetime TIMESTAMP DEFAULT NOW()
            """
    },
    "2": {
        "applications_table":
            """
            id SERIAL PRIMARY KEY,
            creator_user_id BIGINT REFERENCES users_table(user_id) ON DELETE CASCADE,
            link TEXT NOT NULL,
            cost NUMERIC(20, 2) NOT NULL,
            payment_status INT DEFAULT 0,
            track_number TEXT DEFAULT NULL,
            status INT DEFAULT 0,
            creation_datetime TIMESTAMP DEFAULT NOW()
            """
    },
    "3": {
        "support_chat_table":
            """
            id SERIAL PRIMARY KEY,
            supported_user_id BIGINT REFERENCES users_table(user_id) ON DELETE CASCADE,
            admin_support_id BIGINT DEFAULT NULL,
            chat_status INT DEFAULT 0
            """
    },
    "4": {
        "payments_table":
            """
            id SERIAL PRIMARY KEY,
            creator_user_id BIGINT REFERENCES users_table(user_id) ON DELETE CASCADE,
            invoice_id TEXT NOT NULL,
            hash TEXT NOT NULL,
            transaction_amount NUMERIC(20, 2) NOT NULL,
            dollar_transactions_amount NUMERIC(20, 2) NOT NULL,
            payment_system TEXT NOT NULL,
            status INT DEFAULT 0,
            creation_datetime TIMESTAMP DEFAULT NOW()
            """
    },
    "5": {
        "expense_table":
            """
            id SERIAL PRIMARY KEY,
            creator_user_id BIGINT REFERENCES users_table(user_id) ON DELETE CASCADE,
            type TEXT NOT NULL,
            transaction_amount NUMERIC(20, 2) NOT NULL,
            creation_datetime TIMESTAMP DEFAULT NOW()
            """
    },
    "6": {
        "webtokens_table":
            """
            id SERIAL PRIMARY KEY,
            creator_user_id BIGINT REFERENCES users_table(user_id) ON DELETE CASCADE,
            webtoken TEXT NOT NULL,
            secret_key TEXT NOT NULL,
            creation_datetime TIMESTAMP DEFAULT NOW(),
            expires_at TIMESTAMP NOT NULL,
            attempts INT DEFAULT 3
            """
    },
}

indexes = {
    "idx_users_phone": "users_table(phone_number)",
    "idx_track_number": "packages_table(track_number)"
}

async def create_tables(conn):
    global tables, indexes
    for table_idx, table_info in tables.items():
        table_name = list(table_info.keys())[0]
        table_data = table_info[table_name]
        try:
            await conn.execute(f"CREATE TABLE IF NOT EXISTS {table_name} ({table_data})")
        except Exception as e:
            logger.info(f"Ошибка при обработке таблицы '{table_name}': {e} | create_tables() models.py")

        logger.info(f"Таблица '{table_name}' обработана")

    for index_name, index_data in indexes.items():
        try:
            await conn.execute(f"CREATE INDEX IF NOT EXISTS {index_name} ON {index_data}")
        except Exception as e:
            logger.info(f"Ошибка при создании индекса '{index_name}': {e} | create_tables() models.py")

        logger.info(f"Индекс '{index_name}' обработан")