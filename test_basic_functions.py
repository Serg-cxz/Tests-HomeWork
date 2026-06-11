import pytest

#================================
# ФУНКЦИИ ИЗ "ОСНОВ PYTHON"
#================================

# Функция 1: Сложение двух чисел
def add_numbers(a, b):
    """Возвращает сумму двух чисел"""
    return a + b


# Функция 2: Перевод строки в верхний регистр
def to_uppercase(text):
    """Возвращает строку в верхнем регистре"""
    if not isinstance(text, str):
        return ""
    return text.upper()


# Функция 3: Фильтрация чётных чисел из списка
def filter_even_numbers(numbers):
    """Возвращает список только чётных чисел"""
    return [num for num in numbers if num % 2 == 0]


# ==============================
# ТЕСТЫ С ПАРАМЕТРИЗАЦИЕЙ
# ==============================

# Тест 1: Проверка сложения чисел
@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 5),           # обычные числа
    (0, 0, 0),           # нули
    (-1, 1, 0),          # отрицательное + положительное
    (-5, -3, -8),        # два отрицательных
    (100, 200, 300),     # большие числа
])
def test_add_numbers(a, b, expected):
    """Тестируем функцию сложения с разными наборами данных"""
    assert add_numbers(a, b) == expected


# Тест 2: Проверка перевода в верхний регистр
@pytest.mark.parametrize("text, expected", [
    ("hello", "HELLO"),
    ("world", "WORLD"),
    ("Python", "PYTHON"),
    ("", ""),
    ("123", "123"),
])
def test_to_uppercase(text, expected):
    """Тестируем функцию to_uppercase"""
    assert to_uppercase(text) == expected


# Тест 3: Проверка фильтрации чётных чисел
@pytest.mark.parametrize("numbers, expected", [
    ([1, 2, 3, 4, 5, 6], [2, 4, 6]),
    ([1, 3, 5], []),
    ([2, 4, 6], [2, 4, 6]),
    ([], []),
    ([0, 1, 2], [0, 2]),
])
def test_filter_even_numbers(numbers, expected):
    """Тестируем функцию filter_even_numbers"""
    assert filter_even_numbers(numbers) == expected