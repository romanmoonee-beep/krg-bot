from .webtoken_handler import check_secret_key, close_connection

async def process_web_submit(data):
    action = data["action"]

    if action == "close_connection":
        await close_connection()

    elif action == "secret_key_check":
        result = await check_secret_key(data["secret_key"])
        answer = {
            "action": "secret_key",
            "result": result
        }

        return answer

    print(data)