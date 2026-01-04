# Quickstart Guide: Calculator Development

**Date**: 2026-01-04
**Audience**: Developers implementing the calculator feature

## Getting Started

This guide helps you set up the development environment and understand the project structure for implementing the Basic Arithmetic Calculator.

---

## Prerequisites

- **Python**: 3.10 or higher (per Constitution Principle VII)
- **pip**: Python package manager (comes with Python)
- **Git**: For version control
- **Text Editor/IDE**: VS Code, PyCharm, or similar (optional but recommended)

---

## Development Environment Setup

### 1. Create Virtual Environment

```bash
# Navigate to project root
cd D:\AI-300\gui_calculator

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 2. Install Dependencies

```bash
# Create requirements.txt in project root
cat > requirements.txt << EOF
pytest==7.4.0
pytest-cov==4.1.0
EOF

# Install dependencies
pip install -r requirements.txt
```

### 3. Verify Installation

```bash
python --version          # Should be 3.10+
pytest --version          # Should be installed
python -m tkinter         # Should open Tkinter test window
```

---

## Project Structure Overview

```
D:\AI-300\gui_calculator/
├── src/
│   ├── calculator/           # Business logic (CORE)
│   │   ├── __init__.py
│   │   ├── engine.py         # Arithmetic functions
│   │   ├── exceptions.py     # Custom exceptions
│   │   └── models.py         # Data models
│   │
│   ├── gui/                  # Presentation layer
│   │   ├── __init__.py
│   │   ├── app.py            # Main Tkinter window
│   │   ├── widgets.py        # Custom widgets
│   │   └── styles.py         # Constants & styles
│   │
│   ├── main.py               # Application entry point
│   └── requirements.txt      # Python dependencies
│
├── tests/
│   ├── unit/                 # Unit tests for engine
│   │   ├── test_engine_arithmetic.py
│   │   ├── test_engine_edge_cases.py
│   │   └── test_engine_validation.py
│   │
│   └── integration/          # Integration tests
│       └── test_calculator_workflow.py
│
└── specs/001-gui-calculator/
    ├── spec.md               # Feature specification
    ├── plan.md               # Implementation plan (this)
    ├── research.md           # Design decisions
    ├── data-model.md         # Data structures
    ├── contracts/
    │   └── engine-api.md     # API contract
    └── quickstart.md         # This file
```

---

## Development Workflow

### Phase 1: Implement Core Engine

**Goal**: Build the calculation engine with 90% test coverage.

**Step-by-Step**:

1. **Create test files first** (TDD):
   ```bash
   touch tests/unit/test_engine_arithmetic.py
   touch tests/unit/test_engine_edge_cases.py
   touch tests/unit/test_engine_validation.py
   ```

2. **Write test cases** based on engine-api.md:
   - Test add(), subtract(), multiply(), divide()
   - Test evaluate() with various expressions
   - Test error handling (division by zero, invalid input)
   - Test operator precedence

3. **Implement engine** (src/calculator/engine.py):
   - Implement pure functions (add, subtract, multiply, divide)
   - Implement expression parser
   - Implement evaluate() function
   - Implement custom exceptions

4. **Implement models** (src/calculator/models.py):
   - Result dataclass
   - Expression dataclass
   - DisplayState class

5. **Run tests**:
   ```bash
   pytest tests/unit/ -v
   pytest tests/unit/ --cov=src/calculator --cov-report=html
   ```

6. **Verify 90% coverage**:
   - Open `htmlcov/index.html` in browser
   - Ensure src/calculator/ > 90%

### Phase 2: Implement GUI Layer

**Goal**: Connect GUI to engine, test end-to-end workflow.

**Step-by-Step**:

1. **Create styles** (src/gui/styles.py):
   - Define button labels, colors, fonts
   - Define window size, layout
   - Define operation mappings

2. **Implement app** (src/gui/app.py):
   - Create Tkinter window with grid layout
   - Create display widget (Label or Entry)
   - Create buttons (0-9, operators, =, C)
   - Connect buttons to handlers
   - Call engine.evaluate() on = press

3. **Create entry point** (src/main.py):
   ```python
   from gui.app import CalculatorApp

   if __name__ == "__main__":
       app = CalculatorApp()
       app.run()
   ```

4. **Test workflow** (tests/integration/test_calculator_workflow.py):
   - Test button presses in sequence
   - Test result display
   - Test error messages
   - Test clear button

### Phase 3: Validate & Polish

1. **Manual testing**:
   - Run `python src/main.py`
   - Perform calculations from spec acceptance scenarios
   - Test error cases

2. **Code review** against Constitution principles:
   - Principle I: Is GUI separate from engine?
   - Principle III: Are errors graceful?
   - Principle V: Is input validated?
   - Principle VI: Are calculations < 100ms?
   - Principle VIII: Is code readable?

3. **Performance test**:
   ```bash
   python -c "import time; from src.calculator.engine import evaluate; start=time.time(); evaluate('5+3'); print(f'{(time.time()-start)*1000:.2f}ms')"
   ```

4. **Coverage final check**:
   ```bash
   pytest tests/ --cov=src/calculator --cov-report=term-missing
   ```

---

## Key Implementation Details

### Architectural Separation

**Rule** (Constitution Principle I): Business logic MUST be independent of GUI.

**Correct**:
```python
# engine.py (no imports from gui)
def evaluate(expression: str) -> Result:
    return Result(...)

# app.py (imports from engine)
from calculator.engine import evaluate
```

**Incorrect**:
```python
# DON'T do this!
def calculate(expression: str) -> str:
    # Calling GUI function from business logic
    display_error("Invalid input")
```

### Error Handling

**Rule** (Constitution Principle III): Never crash, show user-friendly messages.

**In Engine**:
```python
def evaluate(expression: str) -> Result:
    try:
        # parse and calculate
        return Result(success=True, value=result)
    except DivisionByZeroError:
        return Result(success=False, error_message="Division by zero is not allowed")
    except InvalidExpressionError:
        return Result(success=False, error_message="Invalid input")
```

**In GUI**:
```python
def on_equals_pressed():
    result = evaluate(self.current_expression)
    if result.success:
        self.display(result.value)
    else:
        self.display(result.error_message)  # Show error, don't crash
```

### Testing Strategy

**TDD Workflow**:

1. **Write test** (RED):
   ```python
   def test_add():
       assert add(5, 3) == 8.0
   ```

2. **Run test** (should FAIL):
   ```bash
   pytest tests/unit/test_engine_arithmetic.py::test_add -v
   # FAILED - add() not implemented
   ```

3. **Implement function** (GREEN):
   ```python
   def add(a: float, b: float) -> float:
       return float(a + b)
   ```

4. **Run test** (should PASS):
   ```bash
   pytest tests/unit/test_engine_arithmetic.py::test_add -v
   # PASSED
   ```

5. **Refactor** (REFACTOR):
   - Improve code readability
   - Add docstrings
   - Verify tests still pass

---

## Common Commands

### Run All Tests
```bash
pytest tests/ -v
```

### Run Specific Test File
```bash
pytest tests/unit/test_engine_arithmetic.py -v
```

### Run Tests with Coverage
```bash
pytest tests/ --cov=src/calculator --cov-report=html
```

### Run Application
```bash
python src/main.py
```

### Check Code Style (Optional)
```bash
pip install black flake8
black src/ tests/
flake8 src/ tests/
```

---

## Debugging Tips

### Print Debug Information
```python
from calculator.engine import evaluate

result = evaluate("5 + 3")
print(f"Result: {result}")
print(f"Success: {result.success}")
print(f"Value: {result.value}")
```

### Run Single Test with Print Output
```bash
pytest tests/unit/test_engine_arithmetic.py::test_add -v -s
```

### Interactive Testing
```bash
python
>>> from src.calculator.engine import evaluate
>>> result = evaluate("5 + 3")
>>> print(result)
>>> result.value
8.0
```

---

## Success Criteria Checklist

- [ ] All tests pass: `pytest tests/ -v`
- [ ] Coverage >= 90%: `pytest --cov=src/calculator --cov-report=term-missing`
- [ ] Application runs: `python src/main.py`
- [ ] Basic calculation works: Press 5, +, 3, = → Display shows 8
- [ ] Operator precedence works: 5 + 3 × 2 = 11 (not 16)
- [ ] Error handling works: 10 ÷ 0 → Shows "Division by zero is not allowed"
- [ ] Clear works: Press C after any calculation → Display resets
- [ ] Code follows Constitution principles (readable, no unsafe eval, etc.)
- [ ] Performance < 100ms: Verified with timing tests

---

## Troubleshooting

### Issue: `ModuleNotFoundError: No module named 'tkinter'`
**Solution**: Tkinter may not be installed. On some systems:
```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# macOS (with Homebrew)
brew install python-tk
```

### Issue: `pytest: command not found`
**Solution**: Ensure pytest is installed in virtual environment:
```bash
pip install pytest pytest-cov
```

### Issue: Tests fail with `DivisionByZeroError not found`
**Solution**: Ensure exceptions.py is created and imported:
```python
# src/calculator/exceptions.py
class CalculationError(Exception):
    pass

class DivisionByZeroError(CalculationError):
    pass
```

### Issue: GUI window doesn't appear
**Solution**: Check that `src/main.py` exists and imports correctly:
```python
from gui.app import CalculatorApp

if __name__ == "__main__":
    app = CalculatorApp()
    app.run()
```

---

## Next Steps

After completing development:

1. **Run `/sp.tasks` command** to generate implementation tasks
2. **Create commit** with implementation
3. **Create pull request** for code review
4. **Merge** to main branch

---

## References

- **Feature Spec**: `spec.md`
- **Implementation Plan**: `plan.md`
- **Design Research**: `research.md`
- **Data Model**: `data-model.md`
- **Engine API Contract**: `contracts/engine-api.md`
- **Constitution**: `.specify/memory/constitution.md`
