from pages.CalculatorPage import CalculatorPage
import allure


@allure.title("Тестирование калькулятора")
@allure.description("Тест проверяет работу калькулятора"
                    "задержку по времени,"
                    "нажатие кнопок, сложение,"
                    "сравнение результата")
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.CRITICAL)
def test_02_calc(driver):
    with allure.step("Открытие страницы калькулятора"):
        page = CalculatorPage(driver)
    with allure.step("Установка задержки 45 секунд"):
        page.set_delay("45")
    with allure.step("Нажатие кнопок"):
        page.calculate()
    with allure.step("Ожидание результата 45 секунд"):
        page.wait_result("15")
    with allure.step("Получение результата и сравнение"):
        assert page.get_result() == "15", "Результат не равен 15"
