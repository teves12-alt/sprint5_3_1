import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import BASE_URL
from locators import BUNS_TAB, SAUCES_TAB, INGREDIENTS_TAB


class TestConstructorNavigation:
    @pytest.fixture
    def setup_constructor(self, driver):
        """Фикстура для подготовки конструктора: открываем страницу и ждём загрузки."""
        driver.get(f"{BASE_URL}/constructor")
        wait = WebDriverWait(driver, 10)
        # Ждём, пока хотя бы одна вкладка станет кликабельной (гарантия загрузки DOM)
        wait.until(EC.element_to_be_clickable(BUNS_TAB))
        return wait

    def test_buns_are_default_and_can_be_reactivated(self, driver, setup_constructor):
        """
        Тест: проверяем, что «Булки» активны по умолчанию.
        Затем переключаемся на другую вкладку и возвращаемся, чтобы убедиться, что переключение работает.
        Это исправляет проблему: мы не просто кликаем на то, что уже активно, а проверяем смену состояния.
        """
        wait = setup_constructor

        # 1. Проверка по умолчанию: булки должны быть активны сразу после загрузки
        buns_element = driver.find_element(*BUNS_TAB)
        assert "active" in buns_element.get_attribute("class"), "Вкладка 'Булки' не активна по умолчанию"

        # 2. Переключаемся на вкладку «Соусы», чтобы уйти с дефолтной
        sauces_button = wait.until(EC.element_to_be_clickable(SAUCES_TAB))
        sauces_button.click()

        # Проверяем, что фокус ушёл с булок (класс active пропал)
        buns_after_switch = driver.find_element(*BUNS_TAB)
        assert "active" not in buns_after_switch.get_attribute("class"), \
            "Вкладка 'Булки' осталась активной после клика на 'Соусы'"

        # 3. Возвращаемся на «Булки»
        buns_button = wait.until(EC.element_to_be_clickable(BUNS_TAB))
        buns_button.click()

        # Финальная проверка: булки снова активны
        buns_final = driver.find_element(*BUNS_TAB)
        assert "active" in buns_final.get_attribute("class"), \
            "Не удалось активировать вкладку 'Булки' после переключения"

    def test_navigate_to_sauces_tab(self, driver, setup_constructor):
        """Тест: переход с дефолтных «Булок» на вкладку «Соусы»."""
        wait = setup_constructor

        sauces_button = wait.until(EC.element_to_be_clickable(SAUCES_TAB))
        sauces_button.click()

        # Проверка: элемент виден и имеет класс active
        sauces_element = driver.find_element(*SAUCES_TAB)
        assert sauces_element.is_displayed(), "Вкладка 'Соусы' не отображается"
        assert "active" in sauces_element.get_attribute("class"), \
            "Вкладка 'Соусы' не стала активной"

    def test_navigate_to_ingredients_tab(self, driver, setup_constructor):
        """Тест: переход с дефолтных «Булок» на вкладку «Начинки»."""
        wait = setup_constructor

        ingredients_button = wait.until(EC.element_to_be_clickable(INGREDIENTS_TAB))
        ingredients_button.click()

        # Проверка: элемент виден и имеет класс active
        ingredients_element = driver.find_element(*INGREDIENTS_TAB)
        assert ingredients_element.is_displayed(), "Вкладка 'Начинки' не отображается"
        assert "active" in ingredients_element.get_attribute("class"), \
            "Вкладка 'Начинки' не стала активной"

