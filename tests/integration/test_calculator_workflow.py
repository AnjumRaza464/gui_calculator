"""Integration tests for calculator workflows."""

import pytest
from src.calculator.engine import evaluate


class TestBasicArithmetic:
    """Test basic arithmetic workflows (US1)."""

    def test_workflow_simple_addition(self):
        """Test workflow: 5 + 3 = 8."""
        result = evaluate("5 + 3")
        assert result.success is True
        assert result.value == 8.0

    def test_workflow_simple_subtraction(self):
        """Test workflow: 10 - 4 = 6."""
        result = evaluate("10 - 4")
        assert result.success is True
        assert result.value == 6.0

    def test_workflow_simple_multiplication(self):
        """Test workflow: 6 * 7 = 42."""
        result = evaluate("6 * 7")
        assert result.success is True
        assert result.value == 42.0

    def test_workflow_simple_division(self):
        """Test workflow: 20 / 4 = 5."""
        result = evaluate("20 / 4")
        assert result.success is True
        assert result.value == 5.0


class TestOperatorPrecedence:
    """Test operator precedence workflows (US1)."""

    def test_workflow_precedence_mult_before_add(self):
        """Test workflow: 5 + 3 * 2 = 11 (not 16)."""
        result = evaluate("5 + 3 * 2")
        assert result.success is True
        assert result.value == 11.0

    def test_workflow_precedence_div_before_sub(self):
        """Test workflow: 10 - 20 / 4 = 5 (not -2.5)."""
        result = evaluate("10 - 20 / 4")
        assert result.success is True
        assert result.value == 5.0

    def test_workflow_precedence_complex(self):
        """Test workflow: 2 + 3 * 4 + 1 = 15."""
        result = evaluate("2 + 3 * 4 + 1")
        assert result.success is True
        assert result.value == 15.0


class TestClearFunctionality:
    """Test clear button workflows (US2)."""

    def test_workflow_clear_after_input(self):
        """Test workflow: Enter 123, clear, display is empty."""
        # First evaluation
        result1 = evaluate("123")
        assert result1.success is True

        # Clear is implicit in calculator state reset
        # This tests that engine handles isolated evaluations
        result2 = evaluate("0")
        assert result2.success is True
        assert result2.value == 0.0

    def test_workflow_clear_allows_new_calculation(self):
        """Test workflow: 5 + 3 = 8, clear, 2 + 2 = 4."""
        result1 = evaluate("5 + 3")
        assert result1.success is True
        assert result1.value == 8.0

        # After clear (simulated by new isolated evaluation)
        result2 = evaluate("2 + 2")
        assert result2.success is True
        assert result2.value == 4.0


class TestErrorHandling:
    """Test error handling workflows (US3)."""

    def test_workflow_division_by_zero_error(self):
        """Test workflow: 10 / 0 = error message."""
        result = evaluate("10 / 0")
        assert result.success is False
        assert result.error_message == "Division by zero is not allowed"

    def test_workflow_division_by_zero_then_clear(self):
        """Test workflow: 10 / 0 = error, then clear and enter new expression."""
        # Error result
        error_result = evaluate("10 / 0")
        assert error_result.success is False

        # After clear (simulated), can enter new expression
        success_result = evaluate("2 + 2")
        assert success_result.success is True
        assert success_result.value == 4.0

    def test_workflow_invalid_input_error(self):
        """Test workflow: Invalid expression = error message."""
        result = evaluate("5 +")
        assert result.success is False
        assert result.error_message == "Invalid input"

    def test_workflow_invalid_empty_expression(self):
        """Test workflow: Empty expression = error message."""
        result = evaluate("")
        assert result.success is False
        assert result.error_message == "Invalid input"

    def test_workflow_consecutive_operators_error(self):
        """Test workflow: 5 + + 3 = error message."""
        result = evaluate("5 + + 3")
        assert result.success is False
        assert result.error_message == "Invalid input"


class TestEndToEndCalculations:
    """End-to-end calculator workflows."""

    def test_e2e_decimal_addition(self):
        """Test end-to-end: 3.5 + 2.5 = 6.0."""
        result = evaluate("3.5 + 2.5")
        assert result.success is True
        assert result.value == 6.0

    def test_e2e_negative_numbers(self):
        """Test end-to-end: -5 + 3 = -2."""
        result = evaluate("-5 + 3")
        assert result.success is True
        assert result.value == -2.0

    def test_e2e_chained_operations(self):
        """Test end-to-end: 5 + 3 - 2 = 6."""
        result = evaluate("5 + 3 - 2")
        assert result.success is True
        assert result.value == 6.0

    def test_e2e_mixed_operations(self):
        """Test end-to-end: 2 * 3 + 4 / 2 = 8."""
        result = evaluate("2 * 3 + 4 / 2")
        assert result.success is True
        assert result.value == 8.0

    def test_e2e_complex_expression(self):
        """Test end-to-end: 100 - 50 * 2 + 25 = 25."""
        # (100) - (50*2) + (25) = 100 - 100 + 25 = 25
        result = evaluate("100 - 50 * 2 + 25")
        assert result.success is True
        assert result.value == 25.0

    def test_e2e_single_digit_result(self):
        """Test end-to-end: 1 + 1 = 2."""
        result = evaluate("1 + 1")
        assert result.success is True
        assert result.value == 2.0

    def test_e2e_zero_result(self):
        """Test end-to-end: 5 - 5 = 0."""
        result = evaluate("5 - 5")
        assert result.success is True
        assert result.value == 0.0
