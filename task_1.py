import queue
import time
import random

''' Ініціалізація черги для зберігання заявок'''
requests_queue = queue.Queue() 

'''Глобальний лічильник для ID заявок'''
request_id = 0


def generate_request():
    global request_id
    request_id += 1
    request = f"Request-{request_id}"
    requests_queue.put(request)
    print(f"Згенеровано нову заявку: {request}")


def process_request():
    if not requests_queue.empty():
        request = requests_queue.get()
        print(f"Обробка заявки: {request}")
        # time.sleep(0.5)  # імітуємо час обробки Do I need it?
    else:
        print("Немає заявок для обробки - черга порожня.")


def main():
    print("Система обробки заявок запущена.")
    print("Натисніть Ctrl + C, щоб завершити програму.\n")

    try:
        while True:
            # Рандомно генеруємо нові заявки (імітація реальної системи)
            if random.random() < 0.7:   # 70% шанс згенерувати нову заявку
                generate_request()

            process_request()
            time.sleep(1)  # затримка між ітераціями

    except KeyboardInterrupt:
        print("\nПрограма завершена користувачем.")


if __name__ == "__main__":
    main()
