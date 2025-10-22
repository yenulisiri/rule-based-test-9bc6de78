import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
import sys
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        result = self.calculator.add(5.5, 2.5)
        self.assertEqual(result, 8.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_add_negative_numbers(self):
        result = self.calculator.add(-5.0, -2.5)
        self.assertEqual(result, -7.5)
        self.assertEqual(self.calculator.getResult(), -7.5)

    def test_subtract_positive_numbers(self):
        result = self.calculator.subtract(10.5, 2.5)
        self.assertEqual(result, 8.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-5.0, -2.0)
        self.assertEqual(result, -3.0)
        self.assertEqual(self.calculator.getResult(), -3.0)

    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(2.5, 4.0)
        self.assertEqual(result, 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_multiply_negative_numbers(self):
        result = self.calculator.multiply(-3.0, -2.0)
        self.assertEqual(result, 6.0)
        self.assertEqual(self.calculator.getResult(), 6.0)

    def test_divide_valid_numbers(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-10.0, -2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaises(ValueError):
            self.calculator.divide(10.0, 0.0)

    def test_get_result(self):
        self.calculator.add(5.0, 3.0)
        result = self.calculator.getResult()
        self.assertEqual(result, 8.0)

    def test_clear(self):
        self.calculator.add(5.0, 3.0)
        self.calculator.clear()
        result = self.calculator.getResult()
        self.assertEqual(result, 0.0)

class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI()
        self.ui.calculator = self.calculator

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_add_operation_ui(self, stdout, mock_input):
        self.ui.start()
        output = stdout.getvalue()
        self.assertIn("5.0 + 3.0 = 8.00", output)
        self.assertIn("Current Result: 8.00", output)
        self.assertIn("Exiting calculator. Goodbye!", output)
        self.assertEqual(self.calculator.getResult(), 8.0)

    @patch('builtins.input', side_effect=['2', '10', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_subtract_operation_ui(self, stdout, mock_input):
        self.ui.start()
        output = stdout.getvalue()
        self.assertIn("10.0 - 2.0 = 8.00", output)
        self.assertIn("Current Result: 8.00", output)
        self.assertIn("Exiting calculator. Goodbye!", output)
        self.assertEqual(self.calculator.getResult(), 8.0)

    @patch('builtins.input', side_effect=['3', '2.5', '4', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_multiply_operation_ui(self, stdout, mock_input):
        self.ui.start()
        output = stdout.getvalue()
        self.assertIn("2.5 * 4.0 = 10.00", output)
        self.assertIn("Current Result: 10.00", output)
        self.assertIn("Exiting calculator. Goodbye!", output)
        self.assertEqual(self.calculator.getResult(), 10.0)

    @patch('builtins.input', side_effect=['4', '10', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_divide_operation_ui(self, stdout, mock_input):
        self.ui.start()
        output = stdout.getvalue()
        self.assertIn("10.0 / 2.0 = 5.00", output)
        self.assertIn("Current Result: 5.00", output)
        self.assertIn("Exiting calculator. Goodbye!", output)
        self.assertEqual(self.calculator.getResult(), 5.0)

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_clear_operation_ui(self, stdout, mock_input):
        self.ui.calculator.add(5.0, 3.0)
        self.ui.start()
        output = stdout.getvalue()
        self.assertIn("Calculator state cleared.", output)
        self.assertIn("Current Result: 0.00", output)
        self.assertIn("Exiting calculator. Goodbye!", output)
        self.assertEqual(self.calculator.getResult(), 0.0)

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_divide_by_zero_error_handling_ui(self, stdout, mock_input):
        self.ui.start()
        output = stdout.getvalue()
        self.assertIn("Calculation error: Cannot divide by zero.", output)
        self.assertIn("Current Result: 0.00", output)
        self.assertIn("Exiting calculator. Goodbye!", output)
        self.assertEqual(self.calculator.getResult(), 0.0)

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_menu_choice_ui(self, stdout, mock_input):
        self.ui.start()
        output = stdout.getvalue()
        self.assertIn("Invalid choice. Please enter a number between 1 and 6.", output)
        self.assertIn("Exiting calculator. Goodbye!", output)

    @patch('builtins.input', side_effect=['1', 'abc', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_invalid_number_input_ui(self, stdout, mock_input):
        self.ui.start()
        output = stdout.getvalue()
        self.assertIn("Invalid input. Please enter a valid floating-point number.", output)
        self.assertIn("Current Result: 0.00", output)
        self.assertIn("Exiting calculator. Goodbye!", output)