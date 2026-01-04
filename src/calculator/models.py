"""Data models for calculator operations."""

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Result:
    """Represents the result of a calculation.

    Attributes:
        success: True if calculation succeeded, False if error occurred
        value: Numeric result (None if error)
        error_message: Error message (None if success)
        original_expression: Original input expression for tracing
    """
    success: bool
    value: Optional[float] = None
    error_message: Optional[str] = None
    original_expression: str = ""

    def __post_init__(self):
        """Validate invariants after initialization."""
        if self.success:
            assert self.value is not None, "success=True requires value to be set"
            assert self.error_message is None, "success=True requires error_message to be None"
        else:
            assert self.value is None, "success=False requires value to be None"
            assert self.error_message is not None, "success=False requires error_message"


@dataclass
class Expression:
    """Represents a mathematical expression.

    Attributes:
        operands: Numbers in the expression
        operators: Operators (+, -, *, /)
        raw_input: Original string input
    """
    operands: List[float]
    operators: List[str]
    raw_input: str

    def __post_init__(self):
        """Validate expression invariants."""
        assert len(self.operands) == len(self.operators) + 1, \
            "Must have one more operand than operators"
        for op in self.operators:
            assert op in ['+', '-', '*', '/'], f"Invalid operator: {op}"


@dataclass
class DisplayState:
    """Tracks calculator display content and input state.

    Attributes:
        display_content: What is shown on display
        current_input: Raw input being typed
        previous_operand: Result from previous calculation
        pending_operator: Operator awaiting second operand
        is_error: True if display shows error message
        last_calculation: Cache of last successful calculation
    """
    display_content: str = ""
    current_input: str = ""
    previous_operand: Optional[float] = None
    pending_operator: Optional[str] = None
    is_error: bool = False
    last_calculation: Optional[Result] = None

    def reset(self):
        """Reset all state to initial empty state."""
        self.display_content = ""
        self.current_input = ""
        self.previous_operand = None
        self.pending_operator = None
        self.is_error = False
        self.last_calculation = None

    def clear_error(self):
        """Clear error state."""
        self.is_error = False
        self.display_content = ""
