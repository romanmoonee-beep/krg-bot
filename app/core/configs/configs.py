from dotenv import load_dotenv
import os
import json

config_path = os.path.join(os.path.dirname(__file__), 'manual_configs.json')

def load_config():
    with open(config_path, 'r', encoding='utf-8') as f:
        return json.load(f)

LOADED_CONFIG = load_config()

def reload_config():
    global LOADED_CONFIG
    LOADED_CONFIG = load_config()
    globals().update(LOADED_CONFIG)

load_dotenv()

def update_configs(new_data, dict_path: tuple = None):
    with open(config_path, 'r', encoding='utf-8') as f:
        config = json.load(f)

    if dict_path:
        target = config
        for key in dict_path[:-1]:
            target = target.setdefault(key, {})
        target[dict_path[-1]] = new_data
    else:
        config.update(new_data)

    with open(config_path, 'w', encoding='utf-8') as f:
        json.dump(config, f, indent=4, ensure_ascii=False)

    reload_config()

BOT_TOKEN = os.getenv("BOT_TOKEN")

DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")

SEO_ADMIN = LOADED_CONFIG["SEO_ADMIN"]
ADMINS_IDS = LOADED_CONFIG["ADMINS_IDS"]
SUPPORT_ID = LOADED_CONFIG["SUPPORT_ID"]
PAYMENT_NOTIFY_ADMIN = LOADED_CONFIG["PAYMENT_NOTIFY_ADMIN"]

EXTRA_CHARGE = LOADED_CONFIG["EXTRA_CHARGE"]

EXTRA_COMMISSION_PERCENT = LOADED_CONFIG["EXTRA_COMMISSION_PERCENT"]
MINIMAL_COMMISSION = LOADED_CONFIG["MINIMAL_COMMISSION"]

CB_TOKEN = os.getenv("CB_TOKEN")
CB_TEST_TOKEN = os.getenv("CB_TEST_TOKEN")
CB_SECRET_KEY = os.getenv("CB_SECRET_KEY")

TEST_PAYMENTS = LOADED_CONFIG["TEST_PAYMENTS"]
CRYPTOBOT_EXPIRES_IN = LOADED_CONFIG["CRYPTOBOT_EXPIRES_IN"]
MINIMAL_TRANSACTION_AMOUNT = LOADED_CONFIG["MINIMAL_TRANSACTION_AMOUNT"]

TELEGRAPH_LINK = "https://telegra.ph/Doortoeuus-RU-09-17"
TELEGRAPH_RULES = "https://telegra.ph/Doortoeuus-RU-09-17-2"
TELEGRAPH_PRICE = "https://telegra.ph/Doortoeuus-RU-09-17-3"
TELEGRAPH_FAQ = "https://telegra.ph/Doortoeuus-RU-09-17"

SPREADSHEET_ID = "1lFOgUlWVEgG_FSA1zm1Aatcd439uzmkvPNnqhwV031U"

FLASK_IP = os.getenv("FLASK_IP")