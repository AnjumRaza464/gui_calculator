---
description: "Task list for calculator implementation based on design artifacts"
---

# Tasks: Basic Arithmetic Calculator

**Input**: Design documents from `/specs/001-gui-calculator/`
**Prerequisites**: plan.md (✅), spec.md (✅), research.md (✅), data-model.md (✅), contracts/engine-api.md (✅), quickstart.md (✅)

**Tests**: Included in each task where applicable
**Organization**: Tasks grouped by feature (User Story) and phase; all acceptance criteria aligned to specification

## Format: `[ID] [P?] [Story] Description`

- **[ID]**: Task identifier (T001, T002, etc.)
- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story (US1, US2, US3) or phase
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown assume current structure

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization, environment, and base structure

- [ ] **T001** [P] **Setup** Create project directory structure in `src/`
  - Create: `src/calculator/`, `src/gui/`, `src/main.py`
  - Create: `tests/unit/`, `tests/integration/`
  - Create: `__init__.py` files in each package
  - **Acceptance**: Directory tree matches plan.md Project Structure
  - **Output**: Empty directories with __init__.py files

- [ ] **T002** [P] **Setup** Initialize Python virtual environment and install dependencies
  - Create: `venv/` (or equivalent for OS)
  - Create: `requirements.txt` with pytest, pytest-cov
  - Run: `pip install -r requirements.txt`
  - **Acceptance**: `pytest --version` succeeds, `python -m tkinter` works
  - **Output**: Virtual environment active, pytest available

- [ ] **T003** [P] **Setup** Create .gitignore for project
  - Add: venv/, __pycache__/, *.pyc, .pytest_cache/, htmlcov/
  - Add: *.egg-info, dist/, build/, .coverage
  - **Acceptance**: Git status shows no unwanted files
  - **Output**: .gitignore file in repo root

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core engine implementation that MUST be complete before GUI work

**⚠️ CRITICAL**: No GUI or integration work can begin until this phase is complete

### A. Data Models & Exceptions

- [ ] **T004** [P] **Foundational** Create exception classes in `src/calculator/exceptions.py`
  - Define: `CalculationError` (base exception)
  - Define: `DivisionByZeroError(CalculationError)` with message "Division by zero is not allowed"
  - Define: `InvalidExpressionError(CalculationError)` with message "Invalid input"
  - **Test Case**: Can raise and catch each exception
  - **Acceptance**: Exceptions match data-model.md specification
  - **Output**: exceptions.py with 3 exception classes

- [ ] **T005** [P] **Foundational** Create data model classes in `src/calculator/models.py`
  - Define: `Result` dataclass (success: bool, value: Optional[float], error_message: Optional[str], original_expression: str)
  - Define: `Expression` dataclass (operands: List[float], operators: List[str], raw_input: str)
  - Define: `DisplayState` class (display_content, current_input, previous_operand, pending_operator, is_error, last_calculation)
  - Add: Type hints for all fields
  - Add: Docstrings for all classes
  - **Acceptance**: Classes match data-model.md, dataclass validation works
  - **Output**: models.py with 3 complete classes

### B. Pure Arithmetic Functions

- [ ] **T006** [P] **Foundational** Write unit tests for arithmetic operations in `tests/unit/test_engine_arithmetic.py`
  - **IMPORTANT**: Write tests FIRST (TDD), ensure they FAIL before implementation
  - Test: `add(5, 3)` → 8.0
  - Test: `add(-5, 3)` → -2.0
  - Test: `add(3.5, 2.5)` → 6.0
  - Test: `subtract(10, 4)` → 6.0
  - Test: `subtract(5, -3)` → 8.0
  - Test: `multiply(6, 7)` → 42.0
  - Test: `multiply(-3, 4)` → -12.0
  - Test: `divide(20, 4)` → 5.0
  - Test: `divide(10, 0)` → raises DivisionByZeroError
  - **Acceptance**: At least 9 test cases, all FAIL before implementation
  - **Output**: test_engine_arithmetic.py with 9+ test cases

- [ ] **T007** **Foundational** Implement arithmetic functions in `src/calculator/engine.py`
  - Implement: `add(a: float, b: float) → float`
  - Implement: `subtract(a: float, b: float) → float`
  - Implement: `multiply(a: float, b: float) → float`
  - Implement: `divide(a: float, b: float) → float` (raises DivisionByZeroError if b == 0)
  - Add: Docstrings matching engine-api.md
  - Add: Type hints for all parameters and returns
  - **Constraint**: Pure functions only (no state, no side effects, no GUI imports)
  - **Acceptance**: All tests from T006 PASS
  - **Output**: engine.py with 4 arithmetic functions

### C. Expression Parsing & Evaluation

- [ ] **T008** [P] **Foundational** Write unit tests for expression parsing in `tests/unit/test_engine_validation.py`
  - **IMPORTANT**: Write tests FIRST (TDD), ensure they FAIL before implementation
  - Test: `"5 + 3"` → valid expression
  - Test: `"5 +"` → invalid (incomplete)
  - Test: `"+5"` → invalid (leading operator)
  - Test: `"5 + + 3"` → invalid (consecutive operators)
  - Test: `""` → invalid (empty)
  - Test: `"5"` → valid (single number)
  - Test: `"3.14"` → valid (decimal)
  - Test: `"-5"` → valid (negative)
  - **Acceptance**: At least 8 test cases covering validation rules
  - **Output**: test_engine_validation.py with 8+ validation tests

- [ ] **T009** [P] **Foundational** Write unit tests for evaluate() function in `tests/unit/test_engine_arithmetic.py` (or separate file)
  - **IMPORTANT**: Write tests FIRST (TDD), ensure they FAIL before implementation
  - Test: `evaluate("5 + 3")` → Result(True, 8.0)
  - Test: `evaluate("10 - 4")` → Result(True, 6.0)
  - Test: `evaluate("6 * 7")` → Result(True, 42.0)
  - Test: `evaluate("20 / 4")` → Result(True, 5.0)
  - Test: `evaluate("5 + 3 * 2")` → Result(True, 11.0) ⚠️ **PRECEDENCE TEST**
  - Test: `evaluate("10 / 0")` → Result(False, "Division by zero is not allowed")
  - Test: `evaluate("5 +")` → Result(False, "Invalid input")
  - **Acceptance**: At least 7 test cases, all FAIL before implementation
  - **Output**: Extended test file with 7+ evaluate() tests

- [ ] **T010** **Foundational** Implement expression parser and evaluate() in `src/calculator/engine.py`
  - Implement: `_parse_expression(expression: str) → Expression` (private)
  - Implement: `_evaluate_expression(expr: Expression) → float` (private)
  - Implement: `evaluate(expression: str) → Result` (public)
  - **Constraint**: Respect operator precedence (× ÷ before + −)
  - **Constraint**: No eval() function (unsafe, violates Principle V)
  - **Constraint**: All input must be validated before calculation
  - **Constraint**: Return Result object, never raise exceptions to caller
  - **Acceptance**: All T008 and T009 tests PASS, handle precedence correctly
  - **Output**: engine.py with evaluate() and helper functions

- [ ] **T011** [P] **Foundational** Write edge case tests in `tests/unit/test_engine_edge_cases.py`
  - **IMPORTANT**: Write tests FIRST (TDD), ensure they FAIL before implementation
  - Test: Division by zero: `"10 / 0"`
  - Test: Decimal precision: `"3.5 + 2.5"` → 6.0
  - Test: Negative numbers: `"-5 + 3"` → -2.0
  - Test: Chained operations: `"5 + 3 - 2"` → 6.0
  - Test: Operator precedence: `"2 + 3 * 4"` → 14.0 (not 20)
  - Test: Large numbers: `"999999 + 1"`
  - Test: Floating-point errors: `"0.1 + 0.2"` (should handle rounding)
  - **Acceptance**: 7+ edge case tests defined
  - **Output**: test_engine_edge_cases.py with 7+ edge cases

- [ ] **T012** **Foundational** Implement edge case handling
  - Implement: Floating-point rounding (0.1 + 0.2 ≠ 0.30000000000000004)
  - Implement: Decimal display formatting (remove trailing zeros)
  - Implement: Large number handling (display formatting if needed)
  - **Acceptance**: All edge case tests from T011 PASS
  - **Output**: engine.py handles all edge cases correctly

**Checkpoint**: All Foundation tests pass - ready for GUI implementation

---

## Phase 3: User Story 1 - Perform Basic Arithmetic (Priority: P1) 🎯 MVP

**Goal**: Users can enter numbers, operators, and get correct results. This is the core calculator functionality.

**Independent Test**: Enter 5, +, 3, =, verify 8 displayed → Calculator works as MVP

### Tests for User Story 1 (REQUIRED)

- [ ] **T013** [P] **US1** Write integration test for basic arithmetic workflow in `tests/integration/test_calculator_workflow.py`
  - **IMPORTANT**: Write tests FIRST (TDD), ensure they FAIL before implementation
  - Test workflow: Create engine → evaluate("5 + 3") → check result = 8.0
  - Test workflow: Create engine → evaluate("10 - 4") → check result = 6.0
  - Test workflow: Create engine → evaluate("6 * 7") → check result = 42.0
  - Test workflow: Create engine → evaluate("20 / 4") → check result = 5.0
  - **Acceptance**: 4+ integration tests for basic arithmetic
  - **Output**: test_calculator_workflow.py with basic arithmetic tests

- [ ] **T014** [P] **US1** Write integration test for operator precedence in `tests/integration/test_calculator_workflow.py`
  - **IMPORTANT**: Write tests FIRST (TDD), ensure they FAIL before implementation
  - Test: `"5 + 3 * 2"` → 11.0 (not 16) — multiplication before addition
  - Test: `"2 + 3 * 4 + 1"` → 15.0 — verify left-to-right for same precedence
  - **Acceptance**: Precedence tests defined and failing
  - **Output**: test_calculator_workflow.py with precedence tests

### Implementation for User Story 1

- [ ] **T015** [P] **US1** Create GUI main window in `src/gui/app.py`
  - Create: CalculatorApp class (inherits from tk.Tk or Frame)
  - Create: Display widget (Label showing current calculation)
  - Create: Button grid (0-9, +, −, ×, ÷, =, C)
  - Layout: Grid layout with appropriate button placement
  - **Constraint**: Display is read-only (no user text input)
  - **Constraint**: No business logic in GUI (no calculate() here)
  - **Acceptance**: Window appears, buttons visible, no crashes
  - **Output**: app.py with GUI layout

- [ ] **T016** [P] **US1** Create styles/constants in `src/gui/styles.py`
  - Define: Button labels (0-9, "+", "−", "×", "÷", "=", "C")
  - Define: Window dimensions
  - Define: Button layout positions
  - Define: Colors and fonts (optional but nice)
  - **Acceptance**: Constants file matches GUI requirements
  - **Output**: styles.py with all constants

- [ ] **T017** **US1** Connect number buttons to input handling in `src/gui/app.py`
  - Implement: `on_number_pressed(num)` method
  - Behavior: Append digit to current input, update display
  - Example: Press 5 → display "5", press 3 → display "53"
  - **Constraint**: Input goes through engine (not direct display update)
  - **Acceptance**: Pressing 5, 3 shows "53" on display
  - **Output**: app.py with number button handlers

- [ ] **T018** **US1** Connect operator buttons to engine in `src/gui/app.py`
  - Implement: `on_operator_pressed(op)` method
  - Behavior: Store current number, store operator, prepare for next operand
  - Example: Enter 5, press +, enter 3 → ready for = to calculate
  - **Constraint**: No immediate calculation (wait for second operand)
  - **Acceptance**: "5 + 3 =" displays 8, not "+"
  - **Output**: app.py with operator button handlers

- [ ] **T019** **US1** Connect equals button to engine evaluation in `src/gui/app.py`
  - Implement: `on_equals_pressed()` method
  - Behavior: Call `engine.evaluate()` with full expression, display result
  - Example: After "5 + 3 =", display changes to "8"
  - **Constraint**: Use engine.evaluate() (from engine-api.md contract)
  - **Acceptance**: All T013 and T014 integration tests PASS
  - **Output**: app.py with equals button handler, tests passing

- [ ] **T020** [P] **US1** Create application entry point in `src/main.py`
  - Implement: Main function that creates and runs CalculatorApp
  - Example: `if __name__ == "__main__": app = CalculatorApp(); app.mainloop()`
  - **Acceptance**: `python src/main.py` opens calculator window
  - **Output**: main.py with entry point

**Checkpoint**: User Story 1 complete - basic arithmetic works end-to-end (T013, T014 tests pass)

---

## Phase 4: User Story 2 - Clear Display (Priority: P2)

**Goal**: Users can press "C" to clear and start new calculation. Important for fixing mistakes.

**Independent Test**: Enter 5, press C, display empty, enter 3, verify 3 displayed → Clear works

### Tests for User Story 2

- [ ] **T021** **US2** Write integration test for clear functionality in `tests/integration/test_calculator_workflow.py`
  - **IMPORTANT**: Write tests FIRST (TDD), ensure they FAIL before implementation
  - Test: After entering "123", press C → display empty ""
  - Test: After calculating 5 + 3 = 8, press C → display empty, next input works
  - **Acceptance**: 2+ clear tests defined and failing
  - **Output**: test_calculator_workflow.py with clear tests

### Implementation for User Story 2

- [ ] **T022** **US2** Implement clear button handler in `src/gui/app.py`
  - Implement: `on_clear_pressed()` method
  - Behavior: Reset all state (display, current_input, pending_operator, previous_operand)
  - Behavior: Display becomes empty ""
  - **Constraint**: No calculation on clear, just reset
  - **Acceptance**: T021 integration tests PASS
  - **Output**: app.py with clear functionality

**Checkpoint**: User Story 2 complete - clearing works (T021 tests pass)

---

## Phase 5: User Story 3 - Handle Error Conditions Gracefully (Priority: P3)

**Goal**: When errors occur (division by zero, invalid input), show user-friendly messages instead of crashing.

**Independent Test**: Enter 10, ÷, 0, =, see "Division by zero is not allowed" → Error handling works

### Tests for User Story 3

- [ ] **T023** [P] **US3** Write integration test for division by zero in `tests/integration/test_calculator_workflow.py`
  - **IMPORTANT**: Write tests FIRST (TDD), ensure they FAIL before implementation
  - Test: `"10 / 0"` → Result shows "Division by zero is not allowed"
  - Test: After error, can press C to clear and continue
  - **Acceptance**: 2+ error handling tests defined
  - **Output**: test_calculator_workflow.py with error tests

- [ ] **T024** [P] **US3** Write integration test for invalid input in `tests/integration/test_calculator_workflow.py`
  - **IMPORTANT**: Write tests FIRST (TDD), ensure they FAIL before implementation
  - Test: `"5 +"` (incomplete) → Result shows "Invalid input"
  - Test: `"+5"` (leading operator) → Result shows "Invalid input"
  - **Acceptance**: 2+ invalid input tests defined
  - **Output**: test_calculator_workflow.py with validation error tests

### Implementation for User Story 3

- [ ] **T025** **US3** Implement error handling in GUI in `src/gui/app.py`
  - Implement: Error message display in display widget
  - Behavior: When `result.success == False`, display `result.error_message`
  - Behavior: Error messages match spec exactly:
    - "Division by zero is not allowed"
    - "Invalid input"
  - **Constraint**: No application crash (try/except around engine calls)
  - **Constraint**: User can press C to clear error and continue
  - **Acceptance**: T023 and T024 integration tests PASS, app doesn't crash
  - **Output**: app.py with error handling

**Checkpoint**: User Story 3 complete - errors handled gracefully (T023, T024 tests pass)

---

## Phase 6: Cross-Cutting Concerns & Polish

**Purpose**: Testing, validation, and preparation for production

- [ ] **T026** [P] **Polish** Verify test coverage >= 90% on calculation engine
  - Run: `pytest tests/ --cov=src/calculator --cov-report=html`
  - **Acceptance**: Coverage report shows src/calculator >= 90%
  - **Output**: Coverage report (htmlcov/index.html)
  - **Constraint**: If < 90%, add more tests before proceeding

- [ ] **T027** [P] **Polish** Verify performance < 100ms per operation
  - Test: Measure time for `evaluate("999 * 999 + 1 - 500")` → should be < 100ms
  - Test: Measure time for `evaluate("10 / 0")` (error case) → should be < 100ms
  - **Acceptance**: All operations complete in < 100ms
  - **Output**: Performance verification notes

- [ ] **T028** [P] **Polish** Code review against Constitution principles
  - Review: Principle I - Is GUI separated from engine? → No calculation logic in gui/
  - Review: Principle II - Single responsibility? → Each module has one purpose
  - Review: Principle III - Graceful errors? → No crashes, user-friendly messages
  - Review: Principle IV - Testing discipline? → 90%+ coverage achieved
  - Review: Principle V - Security? → No eval(), input validated
  - Review: Principle VI - Performance? → < 100ms verified
  - Review: Principle VII - Tech stack? → Python 3.10+, Tkinter, pytest
  - Review: Principle VIII - Code quality? → Clear names, docstrings, no magic numbers
  - **Acceptance**: All 8 principles verified
  - **Output**: Code review checklist completed

- [ ] **T029** **Polish** Verify implementation against specification
  - Review: Feature Specification (spec.md) acceptance scenarios
  - Test: All 3 user stories (P1, P2, P3) working independently
  - Test: All 10 functional requirements implemented
  - Test: All 5 success criteria met
  - **Acceptance**: Specification fully implemented
  - **Output**: Specification compliance checklist

- [ ] **T030** **Polish** Clean up code and add documentation
  - Add: Docstrings to all public functions/classes
  - Add: Type hints to all function signatures
  - Add: Comments for complex logic
  - Format: Code style consistent across files
  - Remove: Unused imports, debug print statements
  - **Acceptance**: Code is readable and self-documenting
  - **Output**: Clean, documented code

- [ ] **T031** [P] **Polish** Run final test suite
  - Run: `pytest tests/ -v` (all tests pass)
  - Run: `pytest tests/ --cov=src/calculator --cov-report=term-missing` (show coverage)
  - **Acceptance**: All tests PASS, coverage >= 90%
  - **Output**: Final test results

---

## Phase 7: Deployment & Documentation (Optional)

- [ ] **T032** **Deploy** Document usage in README.md
  - Explain: How to set up environment
  - Explain: How to run calculator (`python src/main.py`)
  - Explain: How to run tests (`pytest tests/`)
  - **Output**: README.md with usage instructions

- [ ] **T033** **Deploy** Prepare for distribution (optional)
  - Create: setup.py for packaging
  - Create: .github/workflows/test.yml for CI/CD
  - **Output**: Package structure ready for distribution

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-5)**: All depend on Foundational phase completion
  - User stories can proceed in parallel after Phase 2
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Phase 6)**: Depends on all desired user stories being complete
- **Deploy (Phase 7)**: Optional, depends on Polish completion

### Task-Level Dependencies

**Critical Path** (must do sequentially):
1. T001-T003 (Setup) → 2. T004-T005 (Models) → 3. T006-T007 (Arithmetic) → 4. T008-T010 (Parser) → 5. T013-T019 (US1 GUI)

**Parallelizable** (can run simultaneously after Setup):
- T006 + T008 + T009 + T011 (all test files can be written in parallel)
- T007 + T010 + T012 (implementation can follow test phase in parallel)
- T015 + T016 (GUI setup can start when tests are ready)

### Recommended Execution

**MVP (User Story 1 only)**:
1. T001-T003 (Setup)
2. T004-T012 (Foundational - engine only)
3. T013-T020 (US1 - basic arithmetic)
4. T026-T031 (Polish & verify)

**Full Feature**:
1. T001-T003 (Setup)
2. T004-T012 (Foundational)
3. T013-T020 (US1 - arithmetic)
4. T021-T022 (US2 - clear)
5. T023-T025 (US3 - errors)
6. T026-T031 (Polish)
7. T032-T033 (Deploy - optional)

---

## Notes

- **[P] tasks**: Different files, no dependencies (can run in parallel)
- **[Story] label**: Maps task to specific user story for traceability
- **TDD Discipline**: Tests written before implementation (RED → GREEN → REFACTOR)
- **Each phase checkpoint**: Verify tasks pass before proceeding to next
- **Minimum viable product**: Stop after T020 (Phase 3) for working calculator
- **Full feature**: Complete all through T031 (Phase 6) for production quality

---

## Success Criteria Checklist

By task completion:

- [ ] **T001-T003**: Project structure created, pytest installed
- [ ] **T004-T012**: All foundational tests PASS (90%+ coverage)
- [ ] **T013-T020**: US1 tests PASS, basic arithmetic works
- [ ] **T021-T022**: US2 tests PASS, clear button works
- [ ] **T023-T025**: US3 tests PASS, errors handled gracefully
- [ ] **T026-T031**: Coverage 90%+, performance <100ms, all principles verified
- [ ] **T032-T033**: Ready for deployment (optional)

---

## Acceptance Criteria Reference

Each task includes:
- **Constraint**: What must NOT happen (boundaries)
- **Acceptance**: How to verify task is done (measurable)
- **Output**: Artifact produced (deliverable)

Tasks can proceed in order or parallel (within dependency constraints) to optimize development time.
