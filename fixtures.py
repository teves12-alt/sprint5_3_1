# fixtures.py
TEST_DATA = {
    # Данные для проверки ошибок (могут быть статичными)
    "invalid_password_short": {
        "name": "Тестовый Пользователь",
        "email": "test@ya.ru",      # Этот email может быть любым, регистрация не пройдет
        "password": "short"         # меньше 6 символов
    },
    "invalid_password_no_letters": {
        "name": "Тестовый Пользователь",
        "email": "test2@ya.ru",     # Любой email
        "password": "123456"        # Только цифры (если система требует буквы)
    }
}