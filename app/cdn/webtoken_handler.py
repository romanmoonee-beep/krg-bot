import hashlib
import random
import string
from datetime import datetime, timedelta

from app.core.database.database_router import add_table_data, get_table_data, delete_table_data

def hash_sha256(data):
    return hashlib.sha256(data.encode()).hexdigest()

expires_minutes = 15

async def get_webtoken_data(user_id):
    webtoken = (''.join(random.choices(string.ascii_letters + string.digits, k=12)))
    webtoken_hash = hash_sha256(webtoken)

    secretkey = (''.join(random.choices(string.ascii_letters + string.digits, k=24)))
    secretkey_hash = hash_sha256(secretkey)

    expires_time = datetime.now() + timedelta(minutes=expires_minutes)

    webtoken_db_data = {
        "creator_user_id": user_id,
        "webtoken": webtoken_hash,
        "secret_key": secretkey_hash,
        "expires_at": expires_time
    }

    await add_table_data(6, webtoken_db_data)

    webtoken_data = {
        "webtoken": webtoken,
        "secret_key": secretkey
    }
    return webtoken_data

async def check_webtoken_data(webtoken):
    webtoken_hash = hash_sha256(webtoken)
    webtoken_data = await get_table_data(6, "webtoken", webtoken_hash)
    if not webtoken_data:
        return 'invalid_webtoken'
    else:
        return 'success'

async def check_secret_key(secret_key):
    secret_key_hash = hash_sha256(secret_key)
    webtoken_data = await get_table_data(6, "secret_key", secret_key_hash)
    if not webtoken_data:
        result = 'invalid_secret_key'
    else:
        result = 'success'

    return result

    return data

async def close_connection():
    await delete_table_data(6)
