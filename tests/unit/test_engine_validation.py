"""Unit tests for expression validation and parsing."""

import pytest
from src.calculator.engine import evaluate


class TestExpressionValidation:
    """Tests for expression validation."""

    def test_valid_single_number(self):
        """Test that single number is valid."""
        result = evaluate("5")
        assert result.success is True
        assert result.value == 5.0

    def test_valid_decimal_number(self):
        """Test that decimal number is valid."""
        result = evaluate("3.14")
        assert result.success is True
        assert result.value == 3.14

    def test_valid_negative_number(self):
        """Test that negative number is valid."""
        result = evaluate("-5")
        assert result.success is True
        assert result.value == -5.0

    def test_valid_simple_expression(self):
        """Test that simple expression is valid."""
        result = evaluate("5 + 3")
        assert result.success is True

    def test_invalid_empty_expression(self):
        """Test that empty expression is invalid."""
        result = evaluate("")
        assert result.success is False
        assert result.error_message == "Invalid input"

    def test_invalid_leading_operator(self):
        """Test that leading operator is invalid."""
        result = evaluate("+ 5")
        assert result.success is False
        assert result.error_message == "Invalid input"

    def test_invalid_trailing_operator(self):
        """Test that trailing operator is invalid."""
        result = evaluate("5 +")
        assert result.success is False
        assert result.error_message == "Invalid input"

    def test_invalid_consecutive_operators(self):
        """Test that consecutive operators are invalid."""
        result = evaluate("5 + + 3")
        assert result.success is False
        assert result.error_message == "Invalid input"

    def test_invalid_double_decimal_point(self):
        """Test that double decimal point is invalid."""
        result = evaluate("3.14.15")
        assert result.success is False
        assert result.error_message == "Invalid input"

    def test_valid_multiple_spaces(self):
        """Test that multiple spaces don't break parsing."""
        result = evaluate("5   +   3")
        assert result.success is True
        assert result.value == 8.0

    def test_valid_no_spaces(self):
        """Test that no spaces don't break parsing."""
        result = evaluate("5+3")
        assert result.success is True
        assert result.value == 8.0
