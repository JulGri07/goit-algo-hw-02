from collections import deque

def is_palindrome(text: str) -> bool:
    # 1. Нормалізуємо рядок: прибираємо пробіли і приводимо до нижнього регістру
    cleaned_text = ''.join(char.lower() for char in text if char.isalnum())

    # 2. Додаємо всі символи до двосторонньої черги (deque)
    dq = deque(cleaned_text)

    # 3. Порівнюємо символи з обох кінців
    while len(dq) > 1:
        if dq.popleft() != dq.pop():
            return False

    return True


# Приклад використання
if __name__ == "__main__":
    user_input = input("Введіть рядок для перевірки: ")

    if is_palindrome(user_input):
        print("Цей рядок є паліндромом.")
    else:
        print("Цей рядок НЕ є паліндромом.")