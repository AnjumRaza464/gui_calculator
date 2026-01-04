"""GUI styles, constants, and configuration."""

# Window configuration
WINDOW_WIDTH = 400
WINDOW_HEIGHT = 500
WINDOW_TITLE = "Calculator"

# Display configuration
DISPLAY_HEIGHT = 2
DISPLAY_FONT = ("Arial", 28, "bold")
DISPLAY_BG = "#f0f0f0"
DISPLAY_FG = "#000000"

# Button configuration
BUTTON_FONT = ("Arial", 18, "bold")
BUTTON_WIDTH = 5
BUTTON_HEIGHT = 2
BUTTON_BG = "#e0e0e0"
BUTTON_FG = "#000000"
BUTTON_ACTIVE_BG = "#d0d0d0"

# Special button colors
OPERATOR_BG = "#ff9800"
OPERATOR_FG = "#ffffff"
OPERATOR_ACTIVE_BG = "#e68900"

EQUALS_BG = "#4CAF50"
EQUALS_FG = "#ffffff"
EQUALS_ACTIVE_BG = "#45a049"

CLEAR_BG = "#f44336"
CLEAR_FG = "#ffffff"
CLEAR_ACTIVE_BG = "#da190b"

# Button layout (grid positions)
BUTTON_LAYOUT = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+'],
    ['C'],  # Clear button spans full width
]

# Operator mapping
OPERATORS = {
    '+': '+',
    '-': '-',
    '*': '*',
    '/': '/',
}

# Display formatting
MAX_DISPLAY_LENGTH = 20
DECIMAL_PLACES = 10

# Error messages (from engine)
ERROR_DIVISION_BY_ZERO = "Division by zero is not allowed"
ERROR_INVALID_INPUT = "Invalid input"
