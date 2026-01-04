# Data Model: Basic Arithmetic Calculator

**Date**: 2026-01-04
**Phase**: 1 - Design & Contracts
**Status**: Complete

## Overview

This document defines the data structures, entities, and state models for the calculator application. It represents the core domain model that separates business logic from presentation.

## Entity Definitions

### 1. Expression

**Purpose**: Represents a mathematical expression composed of operands and operators.

**Data Structure**:
```python
class Expression:
    """Represents a mathematical expression (e.g., '5 + 3')"""

    operands: List[float]      # Numbers in the expression
    operators: List[str]       # Operators (+, −, ×, ÷)
    raw_input: str            # Original string input (for logging)

    # Invariants:
    # - len(operands) == len(operators) + 1
    # - Each operator must be one of: '+', '-', '*', '/'
    # - Each operand must be a valid float
```

**Example**:
- Input: "5 + 3 × 2"
- Operands: [5, 3, 2]
- Operators: ['+', '×']
- Result (after evaluation): 11

**Validation Rules**:
- Expression must not be empty
- Operators and operands must alternate
- No consecutive operators (invalid: "5 + × 3")
- Each operand must be a valid number

---

### 2. Result

**Purpose**: Represents the outcome of an evaluation—either a successful calculation or an error.

**Data Structure**:
```python
class Result:
    """Represents the result of a calculation"""

    success: bool              # True if calculation succeeded
    value: Optional[float]     # Numeric result (None if error)
    error_message: Optional[str]  # Error message (None if success)
    original_expression: str   # Original input expression (for tracing)

    # Invariants:
    # - If success=True: value must be float, error_message=None
    # - If success=False: value=None, error_message must be non-empty
```

**Example - Success**:
```
success: True
value: 11.0
error_message: None
original_expression: "5 + 3 × 2"
```

**Example - Error**:
```
success: False
value: None
error_message: "Division by zero is not allowed"
original_expression: "10 ÷ 0"
```

**Error Types**:
- `"Division by zero is not allowed"` — When any / operation divides by 0
- `"Invalid input"` — When expression cannot be parsed or evaluated
- Other: Reserved for future error cases

---

### 3. DisplayState

**Purpose**: Tracks the calculator display content and current input state.

**Data Structure**:
```python
class DisplayState:
    """Represents what is currently displayed and input state"""

    display_content: str       # What user sees on screen
    current_input: str         # Raw input being typed (e.g., "5")
    previous_operand: Optional[float]  # Result from previous calculation
    pending_operator: Optional[str]    # Operator awaiting second operand
    is_error: bool             # True if display shows error message
    last_calculation: Optional[Result]  # Cache of last successful calc

    # Invariants:
    # - display_content matches current_input or error message or result
    # - Only one of (current_input, is_error) can be "active" at a time
    # - pending_operator non-None only if awaiting next operand
```

**Example - Fresh Start**:
```
display_content: ""
current_input: ""
previous_operand: None
pending_operator: None
is_error: False
last_calculation: None
```

**Example - After Entering "5 +"**:
```
display_content: "5"
current_input: ""
previous_operand: 5.0
pending_operator: "+"
is_error: False
last_calculation: None
```

**Example - After Error**:
```
display_content: "Division by zero is not allowed"
current_input: ""
previous_operand: None
pending_operator: None
is_error: True
last_calculation: Result(success=False, ...)
```

---

### 4. Operator

**Purpose**: Enumeration of supported operators and their properties.

**Data Structure**:
```python
class Operator:
    """Enumeration of operators with precedence"""

    ADDITION: '+' → precedence=1
    SUBTRACTION: '-' → precedence=1
    MULTIPLICATION: '*' → precedence=2
    DIVISION: '/' → precedence=2

    # Precedence used for evaluation order:
    # - Higher precedence (2) evaluated before lower (1)
    # - Same precedence evaluated left-to-right
    # - Example: 5 + 3 * 2 = 5 + 6 = 11 (not 16)
```

**Display Symbols vs. Internal**:
- Internal representation (for code): +, −, ×, ÷ or +, -, *, /
- Display to user: +, −, ×, ÷
- Parse input: Accept both − and - for subtraction

---

## State Transitions

### Calculator State Machine

```
[INITIAL]
    ↓
[DISPLAY_EMPTY] ← (C pressed)
    ↓
(User presses digit) → [NUMBER_ENTERED]
    ↓
(Operator pressed) → [OPERATOR_ENTERED]
    ↓
(Digit pressed) → [SECOND_NUMBER_ENTERED]
    ↓
(More operators/numbers...) → [CHAINING]
    ↓
(= pressed) → [RESULT_DISPLAYED]
    ↓
(Operator or digit) → back to appropriate state

(Error path from any state):
    ↓
[ERROR_DISPLAYED]
    ↓
(C pressed) → [DISPLAY_EMPTY]
```

### State Details

| State | Display | Pending | User Action | Next State |
|-------|---------|---------|-------------|-----------|
| INITIAL | "" | None | Press digit | NUMBER_ENTERED |
| NUMBER_ENTERED | "5" | None | Press + | OPERATOR_ENTERED |
| OPERATOR_ENTERED | "5" | "+" | Press 3 | SECOND_NUMBER_ENTERED |
| SECOND_NUMBER_ENTERED | "3" | "+" | Press = | RESULT_DISPLAYED |
| RESULT_DISPLAYED | "8" | None | Press + | OPERATOR_ENTERED |
| ERROR_DISPLAYED | "Error msg" | None | Press C | DISPLAY_EMPTY |

---

## Validation Rules

### Input Validation

**Numeric Input**:
- Must be valid decimal number (0-9, single decimal point)
- Leading zeros allowed (0123 → 123)
- Decimal point allowed once per number
- No spaces in input

**Operator Validation**:
- Only valid operators: +, −, ×, ÷ (or +, -, *, /)
- Cannot have consecutive operators (5 + + 3 = invalid)
- Cannot start with × or ÷

**Expression Validation**:
- Must have operand before operator
- Must have operand after operator
- Invalid: "5 +", "+3", "5 + + 3"
- Valid: "5 + 3", "5 + 3 × 2"

---

## Calculation Rules

### Operator Precedence

```
Multiplication (*), Division (/)   → Precedence 2 (evaluated first)
Addition (+), Subtraction (-)      → Precedence 1 (evaluated second)
```

**Examples**:
- `5 + 3 × 2` = 5 + 6 = 11 (not 16)
- `10 − 2 × 3` = 10 − 6 = 4
- `20 ÷ 4 + 1` = 5 + 1 = 6
- `2 × 3 × 4` = 24 (left-to-right for same precedence)

### Division by Zero

**Detection**: When divisor equals 0 (with tolerance for floating-point comparison)

**Handling**:
- Raise `DivisionByZeroError` exception
- Return Result with error_message: "Division by zero is not allowed"
- Preserve display state for user recovery

### Floating-Point Precision

**Issue**: 0.1 + 0.2 ≠ 0.30000000000000004 (floating-point rounding)

**Solution**: Round to meaningful precision (8 decimal places) after calculation

**Display**: Show result with smart rounding (remove trailing zeros, max 2-10 decimal places)

---

## Type Definitions

### Python Type Hints

```python
from typing import List, Optional

# Core Types
Number = Union[int, float]
Operator = Literal['+', '-', '*', '/']

# Model Classes
class Expression:
    operands: List[float]
    operators: List[Operator]
    raw_input: str

class Result:
    success: bool
    value: Optional[float]
    error_message: Optional[str]
    original_expression: str

class DisplayState:
    display_content: str
    current_input: str
    previous_operand: Optional[float]
    pending_operator: Optional[Operator]
    is_error: bool
    last_calculation: Optional[Result]
```

---

## Exception Types

### Custom Exceptions

**1. DivisionByZeroError**
- Raised when: Attempting to divide by zero
- Message: "Division by zero is not allowed"
- Handling: Caught by GUI, displayed to user

**2. InvalidExpressionError**
- Raised when: Expression cannot be parsed or evaluated
- Message: "Invalid input"
- Examples: "5 + + 3", "+ 5", "5 +", malformed numbers
- Handling: Caught by GUI, displayed to user

**3. CalculationError** (Generic)
- Base exception for all calculation-related errors
- Parent of above exceptions
- Used for broader error handling

---

## Relationships & Dependencies

```
GUI Layer:
    ↓
    connects to
    ↓
Calculator Engine (src/calculator/engine.py)
    ↓
    uses
    ↓
DisplayState ← tracks
Expression    ← represents
Result        ← returns
Operator      ← defines
```

**No External Dependencies**: All models are pure data structures, no imports needed except typing.

---

## Design Decisions Rationale

### Why Separate Result from Expression?

**Expression**: Input data (what user typed)
**Result**: Output data (what engine computed)

Separation allows:
- Validation of expression separate from evaluation
- Tracing calculation flow
- Returning both value and error messages
- Caching results for undo/redo (future feature)

### Why DisplayState Separate?

Keeps GUI state management separate from calculation logic:
- GUI only updates DisplayState (no calculation)
- Engine only returns Result (no UI concerns)
- Clear separation of concerns (Principle II)

### Why Operator Precedence in Model?

Defines expected behavior upfront:
- Documents mathematical rules
- Guides parser implementation
- Enables testing of precedence rules
- Future extensibility for more operators

---

## Testing Strategy

### Unit Test Coverage

**Expression Validation**:
- Valid expressions (3 + 5 × 2)
- Invalid expressions (5 +, +3, 5 + + 3)
- Edge cases (0, negative numbers, decimals)

**Result Creation**:
- Success results
- Error results (division by zero, invalid input)

**DisplayState Transitions**:
- Initial state
- State after number entry
- State after operator
- State after equals
- State after error

### Integration Test Coverage

**End-to-End Workflows**:
- Simple addition: 5 + 3 = 8
- Chained operations: 5 + 3 × 2 = 11
- Error recovery: 10 ÷ 0 → error → C → empty
- Negative numbers: 5 + (−3) = 2

---

## Future Extensions

This data model supports future features:
- **History**: Store list of Result objects
- **Undo/Redo**: Store DisplayState snapshots
- **More Operators**: Add power (^), modulo (%), trigonometry
- **Variables**: Store named constants (π, e)
- **Preferences**: User-defined precision, themes
