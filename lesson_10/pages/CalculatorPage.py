import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:

    DELAY_INPUT = (By.CSS_SELECTOR, "#delay")
    BUTTON_7 = (By.XPATH, "//span[normalize-space()='7']")
    BUTTON_PLUS = (By.XPATH, "//span[normalize-space()='+']")
    BUTTON_8 = (By.XPATH, "//span[normalize-space()='8']")
    BUTTON_RESULTS = (By.CSS_SELECTOR, ".btn.btn-outline-warning")
    RESULT_TEXT = (By.CSS_SELECTOR, ".screen")


    @allure.step("Открытие страницы калькулятора")
    def __init__(self, driver,
                 url="https://bonigarcia.dev/selenium-"
                     "webdriver-java/slow-calculator.html"):
        self.driver = driver
        self.driver.get(url)
        self.wait = WebDriverWait(self.driver,10)
        self.delay = 0

    @allure.step("Очистка поля и ввод задержки")
    def set_delay(self, value):
        """
            Устанавливает задержку для выполнения операций на калькуляторе.

            :param value: int — время задержки в секундах.
        """
        self.delay = int(value)
        delay_input = self.wait.until(EC.presence_of_element_located(
            self.DELAY_INPUT
        ))
        delay_input.clear()
        delay_input.send_keys(value)

    @allure.step("Нажатие кнопок")
    def calculate(self):
        """
            Нажимает на несколько кнопок калькулятора по очереди:
            7, +, 8, =.
        """
        self.driver.find_element(*self.BUTTON_7).click()
        self.driver.find_element(*self.BUTTON_PLUS).click()
        self.driver.find_element(*self.BUTTON_8).click()
        self.driver.find_element(*self.BUTTON_RESULTS).click()


    @allure.step("Ожидание результата 45 секунд")
    def wait_result(self, expected):
        """
            Ожидает появления ожидаемого результата
             на экране калькулятора через 45 секунд
        """
        timeout = self.delay + 10
        WebDriverWait(self.driver, timeout).until(
            EC.text_to_be_present_in_element(self.RESULT_TEXT, expected))

    @allure.step("Получение результата и его сравнение")
    def get_result(self):
        """
            Получение результата и его сравнение 15 = 15
        """
        return self.driver.find_element(*self.RESULT_TEXT).text
