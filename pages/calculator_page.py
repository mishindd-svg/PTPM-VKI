from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


class CalculatorPage:
    """Page Object страницы Simple Calculator (globalsqa.com)."""

    URL = "https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/"

    # Локаторы элементов страницы
    _FIRST_INPUT = (By.CSS_SELECTOR, "input[ng-model='a']")
    _SECOND_INPUT = (By.CSS_SELECTOR, "input[ng-model='b']")
    _OPERATION_SELECT = (By.CSS_SELECTOR, "select[ng-model='operation']")
    _RESULT = (By.CSS_SELECTOR, "b.result")
    _INC_A_BUTTON = (By.CSS_SELECTOR, "button[ng-click='inca()']")
    _DEC_A_BUTTON = (By.CSS_SELECTOR, "button[ng-click='deca()']")
    _INC_B_BUTTON = (By.CSS_SELECTOR, "button[ng-click='incb()']")
    _DEC_B_BUTTON = (By.CSS_SELECTOR, "button[ng-click='decb()']")

    def __init__(self, driver, timeout=10):
        self._driver = driver
        self._wait = WebDriverWait(driver, timeout)

    def open(self):
        self._driver.get(self.URL)
        self._wait.until(EC.visibility_of_element_located(self._RESULT))
        return self

    def _type(self, locator, value):
        field = self._wait.until(EC.element_to_be_clickable(locator))
        field.clear()
        field.send_keys(str(value))

    def enter_first_number(self, number):
        self._type(self._FIRST_INPUT, number)

    def enter_second_number(self, number):
        self._type(self._SECOND_INPUT, number)

    def select_operation(self, operation):
        Select(self._driver.find_element(*self._OPERATION_SELECT)).select_by_visible_text(operation)

    def get_operations(self):
        select = Select(self._driver.find_element(*self._OPERATION_SELECT))
        return [option.text for option in select.options]

    def increment_first(self):
        self._driver.find_element(*self._INC_A_BUTTON).click()

    def decrement_first(self):
        self._driver.find_element(*self._DEC_A_BUTTON).click()

    def increment_second(self):
        self._driver.find_element(*self._INC_B_BUTTON).click()

    def decrement_second(self):
        self._driver.find_element(*self._DEC_B_BUTTON).click()

    def get_result_line(self):
        """Вся строка результата, например '2 + 3 = 5'."""
        return self._driver.find_element(*self._RESULT).text

    def get_result(self):
        """Только значение после знака '='."""
        return self.get_result_line().split("=")[-1].strip()

    def calculate(self, first, operation, second):
        """Вводит оба числа, выбирает операцию и возвращает результат."""
        self.enter_first_number(first)
        self.enter_second_number(second)
        self.select_operation(operation)
        # Ждем, пока AngularJS пересчитает строку результата
        expected = f" {operation} {second} ="
        self._wait.until(EC.text_to_be_present_in_element(self._RESULT, expected))
        return self.get_result()
