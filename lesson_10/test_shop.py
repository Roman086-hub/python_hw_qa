import allure
import pytest
import re
from pages.ShopPage import ShopPage


@allure.title("Тестирование магазина")
@allure.description("Тест проверяет выбор товаров,"
                    " переход в корзину,"
                    " оформление покупки,"
                    " сравнение итоговой суммы")
@allure.feature("Магазин")
@allure.severity(allure.severity_level.CRITICAL)
def test_shop(driver):
    with allure.step("Открытие страницы магазина"):
        page = ShopPage(driver)
    with allure.step("Авторизация"):
        page.authorization()
    with allure.step("Выбор товаров в корзину"):
        page.get_products()
    with allure.step("Клик на корзину и переход в корзину"):
        page.basket()
    with allure.step("Клик на кнопку CHECKOUT"):
        page.checkout()
    with allure.step("Заполнения формы"):
        page.form_input()
    with allure.step("Проверка итоговой суммы"):
        total_text = page.get_total()
        match = re.search(r"Total:\s*\$([\d,]+(?:\.\d{1,2})?)", total_text)
        assert match is not None, (
            f"Не удалось извлечь сумму из текста: '{total_text}'"
        )
        total_value = float(match.group(1).replace(",", ""))
        assert total_value == pytest.approx(58.29, abs=0.01), (
            f"Ожидали 58.29, получили {total_value} (текст: '{total_text}')"
        )
