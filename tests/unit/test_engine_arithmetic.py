"""Unit tests for arithmetic operations in calculator engine."""

import pytest
from src.calculator.engine import add, subtract, multiply, divide, evaluate
from src.calculator.exceptions import DivisionByZeroError
from src.calculator.models import Result


class TestArithmeticOperations:
    """Tests for basic arithmetic functions."""

    def test_add_positive_numbers(self):
        """Test addition of positive numbers."""
        assert add(5, 3) == 8.0

    def test_add_negative_numbers(self):
        """Test addition with negative numbers."""
        assert add(-5, 3) == -2.0
        assert add(5, -3) == 2.0
        assert add(-5, -3) == -8.0

    def test_add_decimals(self):
        """Test addition with decimal numbers."""
        assert add(3.5, 2.5) == 6.0

    def test_subtract_positive_numbers(self):
        """Test subtraction of positive numbers."""
        assert subtract(10, 4) == 6.0

    def test_subtract_negative_numbers(self):
        """Test subtraction with negative numbers."""
        assert subtract(5, -3) == 8.0

    def test_multiply_positive_numbers(self):
        """Test multiplication of positive numbers."""
        assert multiply(6, 7) == 42.0

    def test_multiply_negative_numbers(self):
        """Test multiplication with negative numbers."""
        assert multiply(-3, 4) == -12.0
        assert multiply(-3, -4) == 12.0

    def test_multiply_by_zero(self):
        """Test multiplication by zero."""
        assert multiply(5, 0) == 0.0

    def test_divide_positive_numbers(self):
        """Test division of positive numbers."""
        assert divide(20, 4) == 5.0

    def test_divide_negative_numbers(self):
        """Test division with negative numbers."""
        assert divide(-10, 2) == -5.0
        assert divide(-20, -4) == 5.0

    def test_divide_decimals(self):
        """Test division resulting in decimals."""
        result = divide(10, 3)
        assert abs(result - 3.333333333) < 0.0001

    def test_divide_by_zero_raises_error(self):
        """Test that dividing by zero raises DivisionByZeroError."""
        with pytest.raises(DivisionByZeroError):
            divide(10, 0)


class TestEvaluate:
    """Tests for expression evaluation function."""

    def test_evaluate_simple_addition(self):
        """Test evaluating simple addition."""
        result = evaluate("5 + 3")
        assert result.success is True
        assert result.value == 8.0

    def test_evaluate_simple_subtraction(self):
        """Test evaluating simple subtraction."""
        result = evaluate("10 - 4")
        assert result.success is True
        assert result.value == 6.0

    def test_evaluate_simple_multiplication(self):
        """Test evaluating simple multiplication."""
        result = evaluate("6 * 7")
        assert result.success is True
        assert result.value == 42.0

    def test_evaluate_simple_division(self):
        """Test evaluating simple division."""
        result = evaluate("20 / 4")
        assert result.success is True
        assert result.value == 5.0

    def test_evaluate_with_operator_symbols(self):
        """Test evaluating with unicode operator symbols."""
        result = evaluate("5 + 3")
        assert result.success is True
        assert result.value == 8.0

    def test_evaluate_decimal_numbers(self):
        """Test evaluating with decimal numbers."""
        result = evaluate("3.5 + 2.5")
        assert result.success is True
        assert result.value == 6.0

    def test_evaluate_negative_numbers(self):
        """Test evaluating expressions with negative numbers."""
        result = evaluate("-5 + 3")
        assert result.success is True
        assert result.value == -2.0

    def test_evaluate_division_by_zero(self):
        """Test that division by zero returns error result."""
        result = evaluate("10 / 0")
        assert result.success is False
        assert result.error_message == "Division by zero is not allowed"

    def test_evaluate_invalid_empty_expression(self):
        """Test that empty expression returns error."""
        result = evaluate("")
        assert result.success is False
        assert result.error_message == "Invalid input"

    def test_evaluate_invalid_incomplete_expression(self):
        """Test that incomplete expression returns error."""
        result = evaluate("5 +")
        assert result.success is False
        assert result.error_message == "Invalid input"

    def test_evaluate_single_number(self):
        """Test evaluating a single number."""
        result = evaluate("42")
        assert result.success is True
        assert result.value == 42.0

    def test_evaluate_preserves_original_expression(self):
        """Test that result preserves original expression."""
        result = evaluate("5 + 3")
        assert result.original_expression == "5 + 3"
