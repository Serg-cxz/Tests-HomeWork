import pytest
import requests
import time

# ============================================================
# КОНФИГУРАЦИЯ
# ============================================================

YANDEX_TOKEN = "y0__wgBEIr8iZcHGMXEQyCCooHzFw1n1MoOSkqP5N10sWRawWU5g1E4"

BASE_URL = "https://cloud-api.yandex.net/v1/disk/resources"

HEADERS = {
    "Authorization": f"OAuth {YANDEX_TOKEN}",
    "Content-Type": "application/json"
}


# ============================================================
# ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ
# ============================================================

def create_folder(path):
    """Создаёт папку на Яндекс.Диске"""
    params = {"path": path}
    response = requests.put(BASE_URL, headers=HEADERS, params=params)
    return response


def check_folder_exists(path):
    """Проверяет, существует ли папка"""
    params = {"path": path}
    response = requests.get(BASE_URL, headers=HEADERS, params=params)
    return response


def delete_folder(path):
    """Удаляет папку"""
    params = {"path": path}
    response = requests.delete(BASE_URL, headers=HEADERS, params=params)
    return response


# ============================================================
# ТЕСТЫ
# ============================================================

# Тест 1: Успешное создание папки
def test_create_folder_success():
    """Тест: папка успешно создаётся"""
    folder_path = f"/test_folder_api_{int(time.time())}"

    # Создаём папку
    response = create_folder(folder_path)

    # Проверяем код ответа
    assert response.status_code == 201, f"Ожидался 201, получен {response.status_code}"

    # Проверяем, что папка появилась в списке
    check_response = check_folder_exists(folder_path)
    assert check_response.status_code == 200, "Папка не найдена после создания"

    # Удаляем папку после теста
    delete_folder(folder_path)


# Тест 2: Попытка создать папку, которая уже существует
def test_create_folder_already_exists():
    """Тест: ошибка при создании существующей папки"""
    folder_path = f"/test_folder_duplicate_{int(time.time())}"

    # Создаём папку первый раз
    create_folder(folder_path)

    # Пытаемся создать ещё раз
    response = create_folder(folder_path)

    # Должен быть код 409 (Conflict)
    assert response.status_code == 409, f"Ожидался 409, получен {response.status_code}"

    # Удаляем папку
    delete_folder(folder_path)


# Тест 3: Создание папки с неверным токеном
@pytest.mark.parametrize("invalid_token", [
    "invalid_token_123",
    "",
    "wrong_oauth_token"
])
def test_create_folder_invalid_token(invalid_token):
    """Тест: ошибка при использовании неверного токена"""
    folder_path = f"/test_folder_invalid_{int(time.time())}"

    # Заголовки с неверным токеном
    headers = {
        "Authorization": f"OAuth {invalid_token}",
        "Content-Type": "application/json"
    }

    # Пытаемся создать папку
    params = {"path": folder_path}
    response = requests.put(BASE_URL, headers=headers, params=params)

    # Должен быть код 401 (Unauthorized)
    assert response.status_code == 401, f"Ожидался 401, получен {response.status_code}"


# Тест 4: Создание папки с некорректным путём
@pytest.mark.parametrize("invalid_path, expected_code", [
    ("", 400),  # Пустой путь — точно ошибка
    ("/test:folder*", 400),  # Символы : и * недопустимы
    ("/test\\folder", 400),  # Обратный слэш недопустим в имени папки
])
def test_create_folder_invalid_path(invalid_path, expected_code):
    """Тест: ошибка при использовании некорректного пути"""
    params = {"path": invalid_path}
    response = requests.put(BASE_URL, headers=HEADERS, params=params)

    assert response.status_code == expected_code, \
        f"Ожидался {expected_code}, получен {response.status_code}"