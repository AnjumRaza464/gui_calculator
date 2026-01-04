"""Unit tests for edge cases and special scenarios."""

import pytest
from src.calculator.engine import evaluate


class TestEdgeCases:
    """Tests for edge cases and special scenarios."""

    def test_division_by_zero_error(self):
        """Test division by zero handling."""
        result = evaluate("10 / 0")
        assert result.success is False
        assert result.error_message == "Division by zero is not allowed"

    def test_decimal_precision_addition(self):
        """Test decimal precision in addition."""
        result = evaluate("3.5 + 2.5")
        assert result.success is True
        assert result.value == 6.0

    def test_negative_number_addition(self):
        """Test negative number arithmetic."""
        result = evaluate("-5 + 3")
        assert result.success is True
        assert result.value == -2.0

    def test_chained_additions(self):
        """Test multiple additions in sequence."""
        result = evaluate("5 + 3 + 2")
        assert result.success is True
        assert result.value == 10.0

    def test_chained_subtractions(self):
        """Test multiple subtractions in sequence."""
        result = evaluate("10 - 3 - 2")
        assert result.success is True
        assert result.value == 5.0

    def test_operator_precedence_mult_before_add(self):
        """Test that multiplication is evaluated before addition."""
        result = evaluate("5 + 3 * 2")
        assert result.success is True
        assert result.value == 11.0  # Not 16 (which would be left-to-right)

    def test_operator_precedence_div_before_sub(self):
        """Test that division is evaluated before subtraction."""
        result = evaluate("10 - 20 / 4")
        assert result.success is True
        assert result.value == 5.0  # Not -2.5 (which would be left-to-right)

    def test_operator_precedence_complex(self):
        """Test complex operator precedence."""
        result = evaluate("2 + 3 * 4 + 1")
        assert result.success is True
        assert result.value == 15.0  # 2 + 12 + 1

    def test_large_numbers(self):
        """Test handling of large numbers."""
        result = evaluate("999999 + 1")
        assert result.success is True
        assert result.value == 1000000.0

    def test_floating_point_rounding(self):
        """Test floating point rounding in edge cases."""
        # 0.1 + 0.2 = 0.30000000000000004 in Python floats
        result = evaluate("0.1 + 0.2")
        assert result.success is True
        # Check within reasonable tolerance
        assert abs(result.value - 0.3) < 0.0001

    def test_negative_multiplication_result(self):
        """Test negative result from multiplication."""
        result = evaluate("5 * -3")
        assert result.success is True
        assert result.value == -15.0

    def test_negative_division_result(self):
        """Test negative result from division."""
        result = evaluate("-20 / 4")
        assert result.success is True
        assert result.value == -5.0

    def test_zero_as_operand(self):
        """Test zero in various positions."""
        result = evaluate("0 + 5")
        assert result.success is True
        assert result.value == 5.0

    def test_multiplication_by_zero(self):
        """Test multiplication by zero."""
        result = evaluate("999 * 0")
        assert result.success is True
        assert result.value == 0.0

    def test_small_decimal_numbers(self):
        """Test very small decimal numbers."""
        result = evaluate("0.001 + 0.002")
        assert result.success is True
        assert abs(result.value - 0.003) < 0.00001
