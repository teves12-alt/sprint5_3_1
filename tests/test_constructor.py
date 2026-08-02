import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import BASE_URL
from locators import BUNS_TAB, SAUCES_TAB, INGREDIENTS_TAB


@pytest.fixture
def wait_constructor_loaded(driver):
    """Фикстура: открывает конструктор и ждёт загрузки вкладки «Булки»."""
    driver.get(f"{BASE_URL}/constructor")
    wait = WebDriverWait(driver, 10)
    # Ждём, пока кнопка «Булки» станет кликабельной — это надёжный признак загрузки
    wait.until(EC.element_to_be_clickable(BUNS_TAB))
    return wait


class TestConstructorNavigation:

    def test_buns_are_default_and_can_be_reactivated(self, driver, wait_constructor_loaded):
        """
        Проверяем, что «Булки» активны по умолчанию, переключаемся на «Соусы»,
        потом возвращаемся на «Булки» и убеждаемся, что они снова активны.
        """
        wait = wait_constructor_loaded

        # Шаг 1: проверка дефолтного состояния (активны)
        buns_element = driver.find_element(*BUNS_TAB)
        current_classes = buns_element.get_attribute("class")
        assert "active" in current_classes, f"Вкладка 'Булки' не активна по умолчанию. Классы: {current_classes}"

        # Шаг 2: переключаемся на «Соусы»
        sauces_button = wait.until(EC.element_to_be_clickable(SAUCES_TAB))
        sauces_button.click()

        buns_after_switch = driver.find_element(*BUNS_TAB)
        assert "active" not in buns_after_switch.get_attribute("class"), (
            "Вкладка 'Булки' осталась активной после клика на 'Соусы'"
        )

        # Шаг 3: возвращаемся на «Булки»
        buns_button = wait.until(EC.element_to_be_clickable(BUNS_TAB))
        buns_button.click()

        buns_final = driver.find_element(*BUNS_TAB)
        assert "active" in buns_final.get_attribute("class"), (
            "Не удалось активировать вкладку 'Булки' после переключения"
        )

    def test_navigate_to_sauces_tab(self, driver, wait_constructor_loaded):
        """Переход с дефолтных «Булок» на вкладку «Соусы»."""
        wait = wait_constructor_loaded

        sauces_button = wait.until(EC.element_to_be_clickable(SAUCES_TAB))
        sauces_button.click()

        sauces_element = driver.find_element(*SAUCES_TAB)
        assert sauces_element.is_displayed(), "Вкладка 'Соусы' не отображается"
        assert "active" in sauces_element.get_attribute("class"), "Вкладка 'Соусы' не стала активной"

    def test_navigate_to_ingredients_tab(self, driver, wait_constructor_loaded):
        """Переход на вкладку «Ингредиенты»."""
        wait = wait_constructor_loaded

        ingredients_button = wait.until(EC.element_to_be_clickable(INGREDIENTS_TAB))
        ingredients_button.click()

        ingredients_element = driver.find_element(*INGREDIENTS_TAB)
        assert ingredients_element.is_displayed(), "Вкладка 'Ингредиенты' не отображается"
        assert "active" in ingredients_element.get_attribute("class"), "Вкладка 'Ингредиенты' не стала активной"
