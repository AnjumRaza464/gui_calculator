"""Custom exceptions for calculator operations."""


class CalculationError(Exception):
    """Base exception for all calculation-related errors."""
    pass


class DivisionByZeroError(CalculationError):
    """Raised when attempting to divide by zero."""

    def __init__(self, message: str = "Division by zero is not allowed"):
        self.message = message
        super().__init__(self.message)


class InvalidExpressionError(CalculationError):
    """Raised when an expression cannot be parsed or evaluated."""

    def __init__(self, message: str = "Invalid input"):
        self.message = message
        super().__init__(self.message)
