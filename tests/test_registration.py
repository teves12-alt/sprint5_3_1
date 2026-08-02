# test_registration.py
import pytest
import random
import string

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import BASE_URL
from locators import (
    NAME_FIELD,
    EMAIL_FIELD_REG,
    PASSWORD_FIELD_REG,
    REGISTER_BUTTON,
    SUCCESS_MESSAGE,
    ERROR_MESSAGE
)


def generate_unique_email():
    """Генерирует гарантированно уникальный email для каждого прогона теста."""
    random_suffix = ''.join(random.choices(string.digits, k=8))
    return f"regtest{random_suffix}@stellar-burgers.test"


class TestRegistration:
    def test_valid_registration(self, driver):
        """
        Тест: успешная регистрация с уникальными данными.
        
        Логика:
        1. Генерируем уникальные данные.
        2. Заполняем форму (с очисткой полей).
        3. Кликаем.
        4. Ждём только успех. Если его нет — тест падает (это и есть проверка валидности).
        """

        # --- БЛОК 1: ГЕНЕРАЦИЯ ДАННЫХ ---
        unique_email = generate_unique_email()
        user = {
            "name": f"Автотестер {random.randint(1000, 9999)}",
            "email": unique_email,
            "password": "SecurePass123"
        }

        print(f"--- Тест регистрации: {user['email']} ---")

        # --- БЛОК 2: ПЕРЕХОД И ЗАГРУЗКА СТРАНИЦЫ ---
        driver.get(f"{BASE_URL}/register")
        wait = WebDriverWait(driver, 15)

        wait.until(EC.url_contains("register"))
        wait.until(EC.element_to_be_clickable(REGISTER_BUTTON))

        # --- БЛОК 3: ЗАПОЛНЕНИЕ ФОРМЫ ---
        name_field = wait.until(EC.element_to_be_clickable(NAME_FIELD))
        name_field.clear()
        name_field.send_keys(user["name"])

        email_field = wait.until(EC.element_to_be_clickable(EMAIL_FIELD_REG))
        email_field.clear()
        email_field.send_keys(user["email"])

        password_field = wait.until(EC.element_to_be_clickable(PASSWORD_FIELD_REG))
        password_field.clear()
        password_field.send_keys(user["password"])

        # --- БЛОК 4: ОТПРАВКА ФОРМЫ ---
        register_button = wait.until(EC.element_to_be_clickable(REGISTER_BUTTON))
        register_button.click()

        # --- БЛОК 5: ПРОВЕРКА РЕЗУЛЬТАТА ---
        # Ждём появления сообщения об успехе. 
        # Если регистрация не прошла (ошибка валидации и т.д.), успеха не будет,
        # и тест корректно упадет с ошибкой таймаута или ассерта.
        success_msg = wait.until(EC.visibility_of_element_located(SUCCESS_MESSAGE))
        
        assert success_msg.is_displayed(), "Сообщение об успешной регистрации не появилось"

        expected_texts = ["успешно", "registered", "зарегистрирован"]
        assert any(text in success_msg.text.lower() for text in expected_texts), \
            f"Текст сообщения не соответствует ожидаемому. Получено: {success_msg.text}"