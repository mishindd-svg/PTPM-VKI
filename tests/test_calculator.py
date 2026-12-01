import unittest

from selenium import webdriver

from pages.calculator_page import CalculatorPage


class TestSimpleCalculator(unittest.TestCase):
    """UI-тесты Simple Calculator. Тесты работают только через CalculatorPage."""

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.page = CalculatorPage(self.driver).open()

    def tearDown(self):
        self.driver.quit()

    # --- Начальное состояние ---
    def test_nachalnoe_sostoyanie(self):
        self.assertEqual(self.page.get_result_line(), "0 + 0 = 0")

    def test_spisok_operaciy(self):
        # В приложении нет операции возведения в степень (**): только 4 операции
        self.assertEqual(self.page.get_operations(), ["+", "-", "*", "/"])

    # --- Арифметические операции ---
    def test_slozhenie(self):
        self.assertEqual(self.page.calculate(2, "+", 3), "5")

    def test_vychitanie(self):
        self.assertEqual(self.page.calculate(10, "-", 4), "6")

    def test_umnozhenie(self):
        self.assertEqual(self.page.calculate(6, "*", 7), "42")

    def test_delenie(self):
        self.assertEqual(self.page.calculate(7, "/", 2), "3.5")

    # --- Деление на ноль ---
    def test_delenie_na_nol(self):
        # JavaScript дает Infinity, AngularJS выводит его как null
        self.assertEqual(self.page.calculate(5, "/", 0), "null")

    def test_nol_delit_na_nol(self):
        self.assertEqual(self.page.calculate(0, "/", 0), "null")

    # --- Граничные значения ---
    def test_otricatelnye_chisla(self):
        self.assertEqual(self.page.calculate(-5, "+", -3), "-8")

    def test_drobnye_chisla(self):
        self.assertEqual(self.page.calculate(0.3, "+", 0.1), "0.4")

    def test_umnozhenie_na_nol(self):
        self.assertEqual(self.page.calculate(123456, "*", 0), "0")

    def test_bolshie_chisla(self):
        self.assertEqual(self.page.calculate(999999999, "*", 999999999), "999999998000000000")

    def test_nechislovoy_vvod(self):
        self.assertEqual(self.page.calculate("abc", "+", 1), "null")

    # --- Кнопки +1 / -1 ---
    def test_knopki_plyus_minus_odin(self):
        self.page.increment_first()
        self.page.increment_first()
        self.page.decrement_second()
        self.assertEqual(self.page.get_result_line(), "2 + -1 = 1")

    def test_knopki_dlya_vtorogo_chisla_i_pervogo_minus(self):
        self.page.increment_second()
        self.page.decrement_first()
        self.assertEqual(self.page.get_result_line(), "-1 + 1 = 0")


if __name__ == "__main__":
    unittest.main()
