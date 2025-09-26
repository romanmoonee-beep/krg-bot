from flask import Flask, render_template, jsonify, request
from app.cdn.webtoken_handler import check_webtoken_data
from app.cdn.webdata_handler import process_web_submit
import asyncio

app = Flask(__name__)

VALID_TOKENS = {"secret123", "test456"}


@app.route('/admin-dashboard/<webtoken>')
async def admin_dashboard(webtoken):
    result = await check_webtoken_data(webtoken)
    if result == "invalid_webtoken":
        return jsonify({"error": "Invalid token"}), 403
    elif result == "success":
        return render_template('index.html', webtoken=webtoken)


@app.route('/api/data/<token>')
async def get_data(token):
    if token not in VALID_TOKENS:
        return jsonify({"error": "Invalid token"}), 403

    await asyncio.sleep(0.1)

    # Пример данных с сервера
    server_data = {
        "status": "success",
        "message": "Добро пожаловать в админ-панель!",
        "users_count": 42,
        "active_sessions": 5
    }

    return jsonify(server_data)


# Асинхронный API endpoint для отправки данных
@app.route('/api/submit', methods=['POST'])
async def submit_data():
    data = request.json
    print("Получены данные:", data)

    # Имитация асинхронной обработки
    await asyncio.sleep(0.1)  # Замените на реальную асинхронную операцию

    result = await process_web_submit(data)
    return jsonify(result)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)