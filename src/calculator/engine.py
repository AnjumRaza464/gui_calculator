"""Calculator engine providing arithmetic operations and expression evaluation."""

import re
from typing import List, Tuple, Optional
from src.calculator.models import Result, Expression
from src.calculator.exceptions import DivisionByZeroError, InvalidExpressionError


# Operator precedence levels
PRECEDENCE = {'+': 1, '-': 1, '*': 2, '/': 2}


def add(a: float, b: float) -> float:
    """Add two numbers.

    Args:
        a: First operand
        b: Second operand

    Returns:
        Sum of a and b
    """
    return float(a + b)


def subtract(a: float, b: float) -> float:
    """Subtract b from a.

    Args:
        a: Minuend
        b: Subtrahend

    Returns:
        a - b
    """
    return float(a - b)


def multiply(a: float, b: float) -> float:
    """Multiply two numbers.

    Args:
        a: First operand
        b: Second operand

    Returns:
        Product a * b
    """
    return float(a * b)


def divide(a: float, b: float) -> float:
    """Divide a by b.

    Args:
        a: Dividend
        b: Divisor

    Returns:
        a / b

    Raises:
        DivisionByZeroError: If b == 0
    """
    if b == 0:
        raise DivisionByZeroError()
    return float(a / b)


def _tokenize(expression: str) -> List[str]:
    """Tokenize an expression string into operands and operators.

    Args:
        expression: String like "5 + 3 * 2"

    Returns:
        List of tokens: ['5', '+', '3', '*', '2']

    Raises:
        InvalidExpressionError: If tokenization fails
    """
    if not expression or not expression.strip():
        raise InvalidExpressionError()

    # Remove extra whitespace
    expr = expression.strip()

    # Pattern: number (optionally signed) or operator
    # Handles: integers, decimals, negative numbers
    pattern = r'(-?\d+\.?\d*|\d+\.?\d+|[+\-*/])'
    tokens = re.findall(pattern, expr)

    # Verify we tokenized the entire expression
    reconstructed = ''.join(tokens).replace(' ', '')
    original_clean = expr.replace(' ', '')

    if reconstructed != original_clean:
        raise InvalidExpressionError()

    return tokens


def _parse_tokens(tokens: List[str]) -> Tuple[List[float], List[str]]:
    """Parse tokens into operands and operators.

    Args:
        tokens: List of token strings

    Returns:
        Tuple of (operands, operators)

    Raises:
        InvalidExpressionError: If parsing fails
    """
    if not tokens:
        raise InvalidExpressionError()

    operands = []
    operators = []
    expect_operand = True

    for token in tokens:
        if token in ['+', '-', '*', '/']:
            # Operator token
            if expect_operand:
                # This could be unary minus (e.g., "-5" or "5 * -3")
                if token == '-' and len(operands) == len(operators):
                    # Unary minus: negate next number
                    continue
                else:
                    raise InvalidExpressionError()

            operators.append(token)
            expect_operand = True
        else:
            # Number token
            if not expect_operand and operands:
                raise InvalidExpressionError()

            try:
                operands.append(float(token))
            except ValueError:
                raise InvalidExpressionError()

            expect_operand = False

    # Must end with operand, not operator
    if expect_operand:
        raise InvalidExpressionError()

    # Must have len(operands) == len(operators) + 1
    if len(operands) != len(operators) + 1:
        raise InvalidExpressionError()

    return operands, operators


def _evaluate_with_precedence(operands: List[float], operators: List[str]) -> float:
    """Evaluate expression with operator precedence (PEMDAS).

    Args:
        operands: List of numbers
        operators: List of operators

    Returns:
        Result of evaluation

    Raises:
        DivisionByZeroError: If division by zero attempted
        InvalidExpressionError: If evaluation fails
    """
    if not operands:
        raise InvalidExpressionError()

    # Make copies to avoid modifying inputs
    ops = operands.copy()
    oprs = operators.copy()

    # First pass: handle * and / (precedence 2)
    i = 0
    while i < len(oprs):
        if oprs[i] in ['*', '/']:
            a = ops[i]
            b = ops[i + 1]
            op = oprs[i]

            if op == '*':
                result = multiply(a, b)
            else:  # op == '/'
                result = divide(a, b)  # May raise DivisionByZeroError

            # Replace operands and operators
            ops[i] = result
            ops.pop(i + 1)
            oprs.pop(i)
        else:
            i += 1

    # Second pass: handle + and - (precedence 1)
    i = 0
    while i < len(oprs):
        a = ops[i]
        b = ops[i + 1]
        op = oprs[i]

        if op == '+':
            result = add(a, b)
        else:  # op == '-'
            result = subtract(a, b)

        # Replace operands and operators
        ops[i] = result
        ops.pop(i + 1)
        oprs.pop(i)

    if len(ops) != 1:
        raise InvalidExpressionError()

    return ops[0]


def evaluate(expression: str) -> Result:
    """Evaluate a mathematical expression and return the result.

    Args:
        expression: String containing numbers and operators
                   e.g., "5 + 3 * 2"

    Returns:
        Result object with success status, value, and optional error message

    Examples:
        evaluate("5 + 3") → Result(success=True, value=8.0)
        evaluate("10 / 0") → Result(success=False, error_message="Division by zero is not allowed")
        evaluate("5 +") → Result(success=False, error_message="Invalid input")
    """
    try:
        if not expression or not expression.strip():
            return Result(
                success=False,
                error_message="Invalid input",
                original_expression=expression
            )

        # Tokenize
        tokens = _tokenize(expression)

        # Parse into operands and operators
        operands, operators = _parse_tokens(tokens)

        # Evaluate with precedence
        value = _evaluate_with_precedence(operands, operators)

        # Handle floating point rounding
        value = round(value, 8)

        return Result(
            success=True,
            value=value,
            original_expression=expression
        )

    except DivisionByZeroError as e:
        return Result(
            success=False,
            error_message=e.message,
            original_expression=expression
        )
    except (InvalidExpressionError, ValueError, TypeError):
        return Result(
            success=False,
            error_message="Invalid input",
            original_expression=expression
        )
    except Exception:
        return Result(
            success=False,
            error_message="Invalid input",
            original_expression=expression
        )
