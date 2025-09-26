const token = window.location.pathname.split('/').pop();

// Функция для получения данных с сервера
async function fetchData() {
    try {
        
        const response = await fetch(`/api/data/${token}`);
        const data = await response.json();
        
        if (data.error) {
            return;
        }
        
    } catch (error) {
        console.error('Ошибка:', error);
    }
}

// Функция для отправки данных на сервер
async function sendDataToServer(data) {
    try {
        const response = await fetch('/api/submit', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(data)
        });
        
        const result = await response.json();

        await process_answer(result)

        console.log('Ответ сервера:', result);
        return result;
        
    } catch (error) {
        console.error('Ошибка отправки:', error);
        return { error: 'Ошибка подключения' };
    }
}

function sendTestData() {
    const testData = {
        action: 'test',
        timestamp: new Date().toISOString(),
        randomValue: Math.random()
    };
    
    sendDataToServer(testData).then(result => {
        if (result.error) {
            showMessage('Ошибка отправки: ' + result.error, 'error');
        } else {
            showMessage('Данные успешно отправлены!', 'success');
        }
    });
}

document.addEventListener('DOMContentLoaded', function() {
    fetchData();
    sendTestData();
});

async function process_answer(answer) {
    answer_values = Object.values(answer)
    action = answer_values[0]
    if (action == "secret_key") {
        result = answer_values[1]
        if (result == "success") {show_main_container()}
        else {process_invalid_secret_key()}
    }
    console.log("values: " + answer_values + " action: " + action)
}

const secret_key_input = document.getElementById("secret_key_input");
const secret_key_button = document.getElementById("secret_key_button");

secret_key_button.addEventListener("click", async function() {
    secret_key_data = secret_key_input.value;
    data = {
        "action": "secret_key_check",
        "secret_key": secret_key_data
    }
    await sendDataToServer(data)
})

const sigin_form = document.getElementById("sigin_form_container");
let attempts = 3;
const secret_key_warning_span = document.getElementById("secret_key_warning_span")

function show_main_container() {
    sigin_form.classList.remove("__enable");
}

async function process_invalid_secret_key() {
    if (attempts == 1) {
        secret_key_button.style.pointerEvents = "none"
        data = {
            "action": "close_connection"
        }
        await sendDataToServer(data)
        location.reload()
        return
    };
    let warning_text = document.querySelector(".secret_key_warning");
    warning_text.classList.add("__enable");
    attempts -= 1;
    secret_key_warning_span.textContent = attempts;
}