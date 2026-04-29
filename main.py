1.get_days_form_today(date)
from datetime import datetime

def get_days_from_today(date: str) -> int:
    """
    Розраховує кількість днів між заданою датою та сьогоднішньою.

    :param date: рядок у форматі 'YYYY-MM-DD'
    :return: різниця в днях (int), від'ємна якщо дата в майбутньому
    """
    try:
        input_date = datetime.strptime(date, "%Y-%m-%d").date()
        today = datetime.today().date()
        return (today - input_date).days
    except ValueError:
        print("Помилка: неправильний формат дати. Використовуйте 'YYYY-MM-DD'")
        return 0
2.get_numbers_ticket(min,max,quantity)
mport random

def get_numbers_ticket(min: int, max: int, quantity: int) -> list:
    """
    Генерує унікальні випадкові числа для лотереї.

    :param min: мінімальне число (>= 1)
    :param max: максимальне число (<= 1000)
    :param quantity: кількість чисел
    :return: відсортований список унікальних чисел або []
    """

    # перевірка вхідних даних
    if (
        min < 1 or
        max > 1000 or
        quantity > (max - min + 1) or
        quantity <= 0 or
        min > max
    ):
        return []

    numbers = random.sample(range(min, max + 1), quantity)
    return sorted(numbers)
3.normalize_phone(phone_number)
import re

def normalize_phone(phone_number: str) -> str:
    """
    Нормалізує телефонний номер до формату +380XXXXXXXXX
    """

    # залишаємо тільки цифри і +
    cleaned = re.sub(r"[^\d+]", "", phone_number.strip())

    # якщо вже є +
    if cleaned.startswith("+"):
        number = cleaned

    else:
        number = "+" + cleaned

    # обробка українських номерів
    if number.startswith("+380"):
        return number
    elif number.startswith("+80"):
        return "+3" + number[1:]
    elif number.startswith("380"):
        return "+" + number
    else:
        return "+38" + number.lstrip("+")
