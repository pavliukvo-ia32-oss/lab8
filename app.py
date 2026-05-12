import requests
import time
import random

URL = "http://localhost:8080/python.app"

def send_log():
    payload = {
        "level": random.choice(["INFO", "WARNING", "ERROR"]),
        "message": "Тестова подія",
        "user": "Veronika",
        "service": "my_test_app"
    }
    try:
        response = requests.post(URL, json=payload)
        print(f"Відправлено: {payload['level']} | Статус: {response.status_code}")
    except Exception as e:
        print(f"Помилка: {e}")

if __name__ == "__main__":
    print("Генератор логів запущено")
    while True:
        send_log()
        time.sleep(3) 
