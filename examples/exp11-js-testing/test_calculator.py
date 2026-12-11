"""Exercise 11 - test a JavaScript page with Selenium and unittest."""
import unittest
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

PAGE = Path(__file__).with_name("calculator.html").resolve().as_uri()


class CalculatorTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        options = webdriver.ChromeOptions()
        options.add_argument("--headless=new")
        cls.driver = webdriver.Chrome(options=options)

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()

    def compute(self, a, op, b):
        d = self.driver
        d.get(PAGE)
        d.find_element(By.ID, "a").send_keys(a)
        Select(d.find_element(By.ID, "op")).select_by_value(op)
        d.find_element(By.ID, "b").send_keys(b)
        d.find_element(By.ID, "calc").click()
        return d.find_element(By.ID, "result").text

    def test_addition(self):
        self.assertEqual(self.compute("12", "+", "8"), "Result: 20")

    def test_subtraction(self):
        self.assertEqual(self.compute("10", "-", "4"), "Result: 6")

    def test_multiplication(self):
        self.assertEqual(self.compute("6", "*", "7"), "Result: 42")

    def test_division(self):
        self.assertEqual(self.compute("9", "/", "2"), "Result: 4.5")

    def test_divide_by_zero(self):
        self.assertEqual(self.compute("5", "/", "0"), "Result: Cannot divide by zero")

    def test_empty_input(self):
        self.assertEqual(self.compute("", "+", "3"), "Please enter both numbers")


if __name__ == "__main__":
    unittest.main(verbosity=2)
