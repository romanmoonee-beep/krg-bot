import requests

def get_usdt_to_rub_rate():
    url = "https://www.cbr-xml-daily.ru/daily_json.js"
    resp = requests.get(url)
    resp.raise_for_status()
    data = resp.json()
    return float(data["Valute"]["USD"]["Value"])

def convert_rub_to_usd(amount):
    if amount == 0:
        return 0.00
    exchange_rate = get_usdt_to_rub_rate()
    convert_amount = round(float(amount) / exchange_rate, 2)
    return convert_amount