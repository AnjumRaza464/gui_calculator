# Research: Basic Arithmetic Calculator

**Date**: 2026-01-04
**Phase**: 0 - Research & Clarifications
**Status**: Complete

## Overview

This document consolidates research findings, design decisions, and clarifications for the calculator feature implementation. All NEEDS CLARIFICATION items from the plan have been resolved through informed decisions based on Constitution principles, industry standards, and feature specification requirements.

## Research Questions & Decisions

### RQ-001: Expression Evaluation Strategy

**Question**: How should the calculator evaluate mathematical expressions? Should it follow standard order of operations (PEMDAS), or evaluate left-to-right?

**Context**: Specification requires (FR-010) evaluation according to standard mathematical order of operations.

**Options Considered**:
1. **Left-to-Right Evaluation**: Simple to implement; matches basic calculators; contradicts FR-010
2. **Standard Order of Operations (PEMDAS)**: More complex; matches FR-010; user expectation
3. **Postfix/RPN**: Most robust; avoids ambiguity; uncommon for GUI calculators

**Decision**: ✅ **Standard Order of Operations (PEMDAS)**

**Rationale**:
- Explicitly required by FR-010
- Aligns with user expectations for calculator behavior
- Modern best practice for calculator applications
- Feasible implementation using expression parsing

**Implementation Approach**:
- Parse expression into tokens (numbers, operators)
- Build evaluation tree respecting operator precedence
- Alternative: Use Python's built-in eval() for arithmetic but REJECT for security reasons (Principle V - no unsafe evaluation)
- Safe approach: Implement custom expression parser using token-based evaluation

---

### RQ-002: Decimal Precision & Display

**Question**: How should decimal numbers be handled in display and storage? What precision is needed?

**Context**: Specification supports decimal numbers (FR-003) with assumption of "at least 2 decimal places". SC-002 requires <100ms response, suggesting simple arithmetic without complex rounding.

**Options Considered**:
1. **Float with automatic rounding**: Python's float type; potential precision issues
2. **Decimal module**: High precision; slower but still well under 100ms
3. **Fixed-point arithmetic**: Overkill for basic calculator

**Decision**: ✅ **Python's float type with smart display rounding**

**Rationale**:
- Python float is 64-bit IEEE 754, sufficient for calculator use
- Performance well under 100ms constraint
- Built-in support, no additional dependencies
- Display formatting to 2-10 decimal places with trailing zero removal

**Implementation Details**:
- Store calculations as Python float
- Display with .2f to .10f formatting (user preference, default 2)
- Remove trailing zeros from display (5.00 displays as 5)
- Handle floating-point errors (e.g., 0.1 + 0.2) with rounding tolerance

---

### RQ-003: Negative Number Input

**Question**: How should users input negative numbers? Via negation operator or dedicated button?

**Context**: Specification (FR-004) requires support for negative numbers. User input assumption mentions "via negative operator (−) before a number or via number negation."

**Options Considered**:
1. **Negation Button (+/−)**: Toggles sign of current number; familiar from calculator UI
2. **Subtract Operator First**: Operator then number (−3 means subtract 3)
3. **Unary Minus Only**: Parse − at start or after operator as unary

**Decision**: ✅ **Combination: Negation Button (+/−) + Unary Minus Support**

**Rationale**:
- Negation button (±) is standard UI pattern, familiar to users
- Allows entering −3 directly without prior number
- Supports expressions like "5 × −3" via unary minus parsing
- Aligns with user expectations and calculator conventions

**Implementation Details**:
- Button labeled "±" toggles sign of current operand
- Parser recognizes − after operators as unary (not binary subtraction)
- Examples: "−5 + 3" = −2, "5 × −2" = −10

---

### RQ-004: Error Recovery & State Management

**Question**: After an error (division by zero), what state should calculator be in? Should clear reset everything or just the error message?

**Context**: User Story 3 accepts error recovery; specification requires (FR-008) "Invalid input" and (FR-007) division by zero errors; users expect to clear and start new calculation.

**Options Considered**:
1. **Full Reset**: Clear all state on error; simple but loses user's work
2. **Error Message Only**: Show error but keep previous calculation; user must manually clear
3. **Error + Graceful Recovery**: Show error, "C" clears error; allow user choice

**Decision**: ✅ **Error Message Display + Clear Button Resets**

**Rationale**:
- Clear button (C) always resets everything, including errors (per Acceptance Scenario US3.3)
- Error message doesn't destroy user's expression
- User has control: see error, press C to clear and start over
- Aligns with Constitution Principle III (graceful error handling)

**Implementation Details**:
- Display state includes: current_input, previous_operand, operator, error_message
- Error sets error_message but preserves calculation state
- "C" button resets all state to empty/initial
- Next number entry after error clears error message

---

### RQ-005: Chained Operations Support

**Question**: Should calculator support chained operations (e.g., "5 + 3 − 2 =" without intermediate "=" presses)?

**Context**: Edge case identifies "chained operations" as unknown behavior; specification assumes standard evaluation order (FR-010).

**Options Considered**:
1. **Calculator Mode (No Chaining)**: Require "=" after each operation; simpler implementation
2. **Intelligent Chaining**: Support "5 + 3 − 2 =" with automatic intermediate evaluation
3. **Hybrid**: Chain with lower precedence only (+ and −), not × and ÷

**Decision**: ✅ **Full Chained Operations with Standard Precedence**

**Rationale**:
- Specification requires standard order of operations (FR-010)
- User expectation: "5 + 3 × 2 =" should equal 11 (not 16)
- Proper implementation of RQ-001 naturally supports chaining
- More intuitive user experience

**Implementation Details**:
- Expression parser evaluates entire expression on "=" press
- Respects operator precedence: × and ÷ before + and −
- Example: "5 + 3 × 2 −" followed by "4 =" evaluates as 5 + (3×2) − 4 = 7

---

### RQ-006: GUI Framework Validation

**Question**: Is Tkinter the right choice? What are alternatives?

**Context**: Constitution Principle VII mandates Tkinter (or compatible). Feature is desktop GUI calculator.

**Options Considered**:
1. **Tkinter**: Built-in, lightweight, cross-platform, sufficient for simple GUI
2. **PyQt5/PyQt6**: Powerful, modern, requires separate installation, overkill
3. **PySimpleGUI**: Simpler than Tkinter, but less control
4. **PyGame**: Game framework, not suitable for calculator UI

**Decision**: ✅ **Tkinter (per Constitution)**

**Rationale**:
- Constitution Principle VII explicitly mandates Tkinter
- Built-in with Python, no additional dependencies
- Sufficient for calculator UI (buttons, display, layout)
- Cross-platform support (Windows, macOS, Linux)
- Well-documented and familiar

**Implementation Details**:
- Grid layout for buttons (4×4 or 5×4 depending on button count)
- Entry/Label widget for display
- Button callbacks connect to calculation engine
- Responsive to 100ms performance constraint

---

### RQ-007: Testing Strategy & Coverage

**Question**: What testing strategy ensures 90% coverage on calculation engine while keeping GUI testing minimal?

**Context**: Constitution Principle IV requires 90% coverage on calculation logic; GUI testing not required.

**Options Considered**:
1. **Unit Tests Only**: Test engine functions; mock GUI; simple
2. **Unit + Integration**: Engine tests + workflow tests; comprehensive
3. **TDD**: Write tests first, implement second; discipline-driven

**Decision**: ✅ **TDD (Test-Driven Development) with Unit + Integration**

**Rationale**:
- Constitution Principle IV supports testing discipline
- TDD ensures coverage from start (write tests before code)
- Unit tests isolate engine functions (pure functions, easy to test)
- Integration tests validate GUI ↔ Engine interaction
- No GUI unit tests (per principle), but integration tests cover workflows

**Test Categories**:
- test_engine_arithmetic.py: Basic operations (+, −, ×, ÷)
- test_engine_edge_cases.py: Division by zero, decimals, large numbers, negatives
- test_engine_validation.py: Input validation, error handling
- test_calculator_workflow.py: End-to-end workflows from GUI perspective

**Coverage Target**: 90%+ on src/calculator/engine.py and src/calculator/models.py

---

## Design Decisions Summary

| Decision | Choice | Justification |
|----------|--------|---------------|
| Expression Evaluation | PEMDAS (Standard Order) | Specification FR-010, user expectation |
| Decimal Precision | Python float with smart display | Performance, built-in, sufficient |
| Negative Numbers | ± Button + Unary Minus | Standard UI, flexible input |
| Error Recovery | Error display + Clear reset | User control, graceful handling |
| Chained Operations | Full support with precedence | Specification FR-010, proper math |
| GUI Framework | Tkinter | Constitution VII mandate |
| Testing | TDD Unit + Integration | Constitution IV, discipline-driven |

---

## Architecture Implications

### Architectural Pattern

**Layered Architecture**:
1. **Business Logic Layer** (src/calculator/): Pure functions, no UI dependencies
2. **Application Layer** (src/main.py): Orchestration
3. **Presentation Layer** (src/gui/): Tkinter GUI, no calculation logic

### Key Components

**Engine Module** (src/calculator/engine.py):
- Functions: add(), subtract(), multiply(), divide(), evaluate(expression_string)
- Exceptions: DivisionByZeroError, InvalidExpressionError
- Pure functions (no state, deterministic)

**Models Module** (src/calculator/models.py):
- Expression: Represents input/output
- Result: Calculation result or error
- DisplayState: Current display content

**GUI Module** (src/gui/app.py):
- Tkinter application, no calculation logic
- Button handlers call engine functions
- Display updates from engine results

---

## Risks & Mitigations

| Risk | Impact | Mitigation |
|------|--------|-----------|
| Floating-point precision errors | Wrong results (e.g., 0.1 + 0.2) | Implement rounding tolerance in engine |
| Expression parser complexity | Maintenance burden | Start simple (sequential parsing), add precedence if needed |
| GUI thread blocking | Unresponsive UI | Keep calculations in main thread (simple arithmetic is fast) |
| 90% test coverage not achieved | Code quality regression | TDD discipline, measure coverage early and often |

---

## Next Steps

Phase 1 Design will:
1. Create detailed data model specification (data-model.md)
2. Define API contracts between GUI and Engine (contracts/)
3. Develop quickstart guide for developers (quickstart.md)
4. Create project structure in source tree
