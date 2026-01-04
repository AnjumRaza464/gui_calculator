# Engine API Contract

**Date**: 2026-01-04
**Module**: `src/calculator/engine.py`
**Audience**: GUI layer, integration tests

## Overview

This document defines the public API contract for the Calculator Engine. It specifies the functions, signatures, behavior, and error handling expected by the GUI layer.

## Module: `calculator.engine`

### Purpose

Pure calculation engine providing arithmetic operations. No side effects, no state, no UI dependencies.

---

## Function Signatures

### 1. `evaluate(expression: str) → Result`

**Purpose**: Evaluate a complete mathematical expression and return the result.

**Signature**:
```python
def evaluate(expression: str) -> Result:
    """
    Evaluate a mathematical expression and return the result.

    Args:
        expression: String containing numbers and operators
                   e.g., "5 + 3 × 2"

    Returns:
        Result object with:
        - success=True and value=<float> if evaluation succeeded
        - success=False and error_message=<str> if evaluation failed

    Raises:
        None (all errors returned in Result object)

    Performance:
        - Must complete in < 100ms (per Constitution Principle VI)
        - Typical: < 1ms for simple expressions

    Examples:
        evaluate("5 + 3") → Result(success=True, value=8.0)
        evaluate("10 ÷ 0") → Result(success=False, error_message="Division by zero is not allowed")
        evaluate("5 +") → Result(success=False, error_message="Invalid input")
        evaluate("5 + 3 × 2") → Result(success=True, value=11.0)
    """
```

**Detailed Behavior**:

| Input | Output | Notes |
|-------|--------|-------|
| "5 + 3" | Result(True, 8.0) | Basic addition |
| "10 − 4" | Result(True, 6.0) | Subtraction (− symbol) |
| "6 × 7" | Result(True, 42.0) | Multiplication (× symbol) |
| "20 ÷ 4" | Result(True, 5.0) | Division (÷ symbol) |
| "5 + 3 × 2" | Result(True, 11.0) | Operator precedence (6 before adding 5) |
| "10 ÷ 0" | Result(False, "Division by zero is not allowed") | Division by zero |
| "5 +" | Result(False, "Invalid input") | Incomplete expression |
| "+5" | Result(False, "Invalid input") | Leading operator |
| "5 + + 3" | Result(False, "Invalid input") | Consecutive operators |
| "3.14 + 2.86" | Result(True, 6.0) | Decimal numbers |
| "−5 + 3" | Result(True, −2.0) | Negative start number |
| "5 × −2" | Result(True, −10.0) | Unary minus in expression |
| "" | Result(False, "Invalid input") | Empty expression |

**Input Validation Rules**:
- Numbers may be integers or decimals (single . allowed)
- Operators must be: +, −, ×, ÷ (or +, -, *, / in code)
- Operators must not be consecutive
- Expression must not start with binary operator
- Expression must not end with operator

**Error Messages** (exact strings):
- `"Division by zero is not allowed"` — Any / by 0
- `"Invalid input"` — Any parsing error

---

### 2. `add(a: float, b: float) → float`

**Purpose**: Add two numbers (pure function for testability).

**Signature**:
```python
def add(a: float, b: float) -> float:
    """
    Add two numbers.

    Args:
        a: First operand
        b: Second operand

    Returns:
        Sum of a and b (as float)

    Examples:
        add(5, 3) → 8.0
        add(−5, 3) → −2.0
        add(3.5, 2.5) → 6.0
    """
```

---

### 3. `subtract(a: float, b: float) → float`

**Purpose**: Subtract two numbers (pure function).

**Signature**:
```python
def subtract(a: float, b: float) -> float:
    """
    Subtract b from a.

    Args:
        a: Minuend
        b: Subtrahend

    Returns:
        a − b (as float)

    Examples:
        subtract(10, 4) → 6.0
        subtract(5, −3) → 8.0
    """
```

---

### 4. `multiply(a: float, b: float) → float`

**Purpose**: Multiply two numbers (pure function).

**Signature**:
```python
def multiply(a: float, b: float) -> float:
    """
    Multiply two numbers.

    Args:
        a: First operand
        b: Second operand

    Returns:
        Product a × b (as float)

    Examples:
        multiply(6, 7) → 42.0
        multiply(−3, 4) → −12.0
        multiply(2.5, 4) → 10.0
    """
```

---

### 5. `divide(a: float, b: float) → float`

**Purpose**: Divide two numbers with error handling.

**Signature**:
```python
def divide(a: float, b: float) -> float:
    """
    Divide a by b.

    Args:
        a: Dividend
        b: Divisor

    Returns:
        a ÷ b (as float)

    Raises:
        DivisionByZeroError: If b == 0

    Examples:
        divide(20, 4) → 5.0
        divide(−10, 2) → −5.0
        divide(10, 0) → raises DivisionByZeroError
    """
```

---

## Exception Types

### `DivisionByZeroError`

**Inherits**: `CalculationError` → `Exception`

**When Raised**: In `divide()` function when divisor is zero

**Attributes**:
- `message`: "Division by zero is not allowed"

**Usage**:
```python
try:
    result = evaluate("10 ÷ 0")
except DivisionByZeroError as e:
    # Handle error (return in Result object)
    pass
```

Note: `evaluate()` does NOT raise exceptions; it returns errors in Result object.

### `InvalidExpressionError`

**Inherits**: `CalculationError` → `Exception`

**When Raised**: During parsing if expression is malformed

**Attributes**:
- `message`: "Invalid input"

**Usage**: Caught internally by `evaluate()` and returned as failed Result.

---

## Data Models

### `Result` (Dataclass)

**Fields**:
```python
@dataclass
class Result:
    success: bool              # True if calculation succeeded
    value: Optional[float]     # Numeric result (None if error)
    error_message: Optional[str]  # Error message (None if success)
    original_expression: str   # Original input for logging
```

**Invariants**:
- If `success=True`: `value` is float, `error_message` is None
- If `success=False`: `value` is None, `error_message` is non-empty string

---

## Usage Examples

### Example 1: Simple Addition
```python
from calculator.engine import evaluate

result = evaluate("5 + 3")
if result.success:
    print(f"Result: {result.value}")  # Output: 5.0 + 3 = 8.0
else:
    print(f"Error: {result.error_message}")
```

### Example 2: Error Handling
```python
result = evaluate("10 ÷ 0")
if not result.success:
    display_error(result.error_message)  # Shows: "Division by zero is not allowed"
```

### Example 3: Chained Operations
```python
result = evaluate("5 + 3 × 2")
assert result.success
assert result.value == 11.0  # Not 16 (respects precedence)
```

---

## Performance Requirements

**Constraint** (Constitution Principle VI):
- Single operation MUST complete in < 100ms
- Typical simple expressions: < 1ms

**Measurement**:
- Performance tested in integration tests
- Timeout of 100ms enforced in production

---

## Testing Contract

### Unit Test Cases (Mandatory)

**Arithmetic Operations**:
- ✅ Basic: add, subtract, multiply, divide
- ✅ Edge cases: negative numbers, decimals, zero
- ✅ Error: division by zero

**Expression Evaluation**:
- ✅ Simple: "5 + 3"
- ✅ Complex: "5 + 3 × 2" (precedence)
- ✅ Chained: "2 × 3 × 4"
- ✅ Invalid: "+5", "5 +", "5 + + 3"
- ✅ Error: "10 ÷ 0"

**Data Types**:
- ✅ Integers: "5 + 3"
- ✅ Decimals: "3.5 + 2.5"
- ✅ Negatives: "−5 + 3", "5 × −2"

**Validation**:
- ✅ Empty: ""
- ✅ Malformed: various invalid patterns
- ✅ Boundary: very large numbers, many decimals

### Coverage Target

**Minimum**: 90% line coverage on `src/calculator/engine.py`

---

## Backwards Compatibility

This is the initial API contract (v1.0). Future versions must:
1. Never remove existing functions
2. Never change existing signatures
3. New functions should be additive only
4. Error messages may evolve with deprecation notice
