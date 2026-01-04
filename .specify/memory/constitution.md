<!-- Sync Impact Report
- Version change: 0.0.0 (template) → 1.0.0 (ratified)
- Added principles: Architectural Independence, Single Responsibility, Error Handling, Testing Discipline, Security Controls, Performance Budgets, Technology Stack, Code Quality
- Added sections: Architectural Rules, Design Principles, Error Handling, Testing, Security, Performance, Technology Constraints, Maintainability, Governance
- Templates flagged for alignment: spec-template.md, plan-template.md, tasks-template.md
- All placeholders resolved; no deferred items.
-->

# Calculator System Constitution

## Core Principles

### I. Architectural Independence
**Rule**: Business logic MUST be independent of GUI framework; GUI must not contain calculation logic; all calculations must pass through a single calculation engine.

**Rationale**: Separating business logic from presentation ensures testability, reusability, and resilience. Changes to the GUI framework (e.g., Tkinter to Qt) must not require calculation logic rewrites.

### II. Single Responsibility
**Rule**: Every function, class, and module must have a single, well-defined responsibility; pure functions are preferred; no hidden side effects in calculation logic.

**Rationale**: Single-responsibility code is easier to test, debug, and maintain. Side effects create hidden dependencies and reduce composability.

### III. Error Handling
**Rule**: Division by zero must raise a controlled exception (not crash); errors must never crash the application; user-facing errors must be human-readable.

**Rationale**: Graceful error handling preserves application stability and provides clear feedback to users and developers for debugging.

### IV. Testing Discipline
**Rule**: All calculation logic must be unit tested; minimum test coverage for core logic is 90%; GUI layer does not require unit tests.

**Rationale**: High test coverage on core logic ensures correctness and enables safe refactoring. GUI testing is expensive relative to logic testing and is covered by integration/manual testing.

### V. Security Controls
**Rule**: No use of unsafe dynamic evaluation (e.g., raw `eval`); input must be validated before calculation.

**Rationale**: Dynamic evaluation introduces code injection risks; validated input prevents undefined behavior and ensures predictable computation.

### VI. Performance Budgets
**Rule**: Single operation must complete under 100ms; no blocking calls in GUI thread.

**Rationale**: Responsive UI requires non-blocking calculations; 100ms threshold aligns with human perception of interactivity.

### VII. Technology Stack
**Rule**: Python version >= 3.10; GUI framework: Tkinter (or compatible); testing framework: pytest.

**Rationale**: Python 3.10+ provides modern language features (pattern matching, type hints); Tkinter is lightweight and bundled; pytest offers excellent test discovery and reporting.

### VIII. Code Quality & Maintainability
**Rule**: Code must be readable and self-documented; magic numbers are forbidden; meaningful variable and method names only.

**Rationale**: Self-documenting code reduces onboarding friction and lowers maintenance costs. Named constants and clear naming are non-negotiable.

## Governance

**Amendment Process**: Constitution changes require justification (rationale), impact analysis on existing code, and documented approval. Version increments follow semantic versioning: MAJOR for backward-incompatible principle changes, MINOR for new principles or expanded guidance, PATCH for clarifications.

**Compliance Review**: All PRs and design decisions must verify alignment with this constitution. Code review MUST explicitly check Principles I–VIII before approval.

**Runtime Guidance**: This constitution is superseded by no other practice. See `CLAUDE.md` for agent-specific development workflows and `README.md` for project-level quickstart guidance.

**Version**: 1.0.0 | **Ratified**: 2026-01-04 | **Last Amended**: 2026-01-04
