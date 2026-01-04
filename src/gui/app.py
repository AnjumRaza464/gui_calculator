"""Tkinter GUI application for calculator."""

import tkinter as tk
from tkinter import font
from src.calculator.engine import evaluate
from src.gui.styles import *


class CalculatorApp(tk.Tk):
    """Calculator application using Tkinter."""

    def __init__(self):
        """Initialize the calculator application."""
        super().__init__()

        # Window configuration
        self.title(WINDOW_TITLE)
        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.resizable(False, False)

        # Display state
        self.display_value = ""
        self.current_expression = ""

        # Create widgets
        self._create_widgets()

    def _create_widgets(self):
        """Create all GUI widgets."""
        # Display frame
        display_frame = tk.Frame(self, bg=DISPLAY_BG, height=100)
        display_frame.pack(fill=tk.BOTH, padx=10, pady=10)
        display_frame.pack_propagate(False)

        # Display label
        self.display_label = tk.Label(
            display_frame,
            text="0",
            font=DISPLAY_FONT,
            bg=DISPLAY_BG,
            fg=DISPLAY_FG,
            anchor="e",
            justify=tk.RIGHT
        )
        self.display_label.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Buttons frame
        buttons_frame = tk.Frame(self)
        buttons_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Create buttons from layout
        for row_idx, row in enumerate(BUTTON_LAYOUT):
            for col_idx, button_label in enumerate(row):
                self._create_button(
                    buttons_frame, button_label, row_idx, col_idx, len(row)
                )

    def _create_button(
        self, parent, label: str, row: int, col: int, cols_in_row: int
    ):
        """Create a calculator button.

        Args:
            parent: Parent frame
            label: Button label/text
            row: Grid row
            col: Grid column
            cols_in_row: Number of columns in this row (for column span)
        """
        if label == 'C':
            # Clear button spans full width
            btn = tk.Button(
                parent,
                text=label,
                font=BUTTON_FONT,
                bg=CLEAR_BG,
                fg=CLEAR_FG,
                activebackground=CLEAR_ACTIVE_BG,
                command=self._on_clear_pressed,
                width=BUTTON_WIDTH * 4,
                height=BUTTON_HEIGHT
            )
            btn.grid(row=row, column=0, columnspan=4, sticky="nsew", padx=2, pady=2)
        elif label == '=':
            # Equals button (special color)
            btn = tk.Button(
                parent,
                text=label,
                font=BUTTON_FONT,
                bg=EQUALS_BG,
                fg=EQUALS_FG,
                activebackground=EQUALS_ACTIVE_BG,
                command=self._on_equals_pressed,
                width=BUTTON_WIDTH,
                height=BUTTON_HEIGHT
            )
            btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
        elif label in ['+', '-', '*', '/']:
            # Operator buttons (special color)
            btn = tk.Button(
                parent,
                text=label,
                font=BUTTON_FONT,
                bg=OPERATOR_BG,
                fg=OPERATOR_FG,
                activebackground=OPERATOR_ACTIVE_BG,
                command=lambda: self._on_operator_pressed(label),
                width=BUTTON_WIDTH,
                height=BUTTON_HEIGHT
            )
            btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
        else:
            # Number and decimal buttons
            btn = tk.Button(
                parent,
                text=label,
                font=BUTTON_FONT,
                bg=BUTTON_BG,
                fg=BUTTON_FG,
                activebackground=BUTTON_ACTIVE_BG,
                command=lambda: self._on_number_pressed(label),
                width=BUTTON_WIDTH,
                height=BUTTON_HEIGHT
            )
            btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)

        # Configure grid weights for responsive layout
        parent.grid_rowconfigure(row, weight=1)
        parent.grid_columnconfigure(col, weight=1)

    def _on_number_pressed(self, number: str):
        """Handle number button press.

        Args:
            number: The number or '.' that was pressed
        """
        # Prevent multiple decimal points
        if number == '.' and '.' in self.current_expression.split()[-1:]:
            return

        # Append to expression
        if self.current_expression == "":
            self.current_expression = number
        else:
            self.current_expression += number

        self.display_value = self.current_expression
        self._update_display()

    def _on_operator_pressed(self, operator: str):
        """Handle operator button press.

        Args:
            operator: The operator (+, -, *, /)
        """
        # If current_expression is empty or ends with operator, don't add another
        if not self.current_expression or self.current_expression.endswith((' + ', ' - ', ' * ', ' / ')):
            return

        # Add operator with spaces
        self.current_expression += f" {operator} "
        self.display_value = self.current_expression
        self._update_display()

    def _on_equals_pressed(self):
        """Handle equals button press."""
        if not self.current_expression:
            return

        # Evaluate expression using engine
        result = evaluate(self.current_expression)

        if result.success:
            # Format result
            if result.value == int(result.value):
                # Remove .0 for whole numbers
                display_value = str(int(result.value))
            else:
                # Format decimals, removing trailing zeros
                display_value = f"{result.value:.10f}".rstrip('0').rstrip('.')

            self.display_value = display_value
            self.current_expression = str(result.value)  # Store for next operation
        else:
            # Show error message
            self.display_value = result.error_message
            self.current_expression = ""

        self._update_display()

    def _on_clear_pressed(self):
        """Handle clear button press."""
        self.current_expression = ""
        self.display_value = "0"
        self._update_display()

    def _update_display(self):
        """Update the display label."""
        if not self.display_value:
            self.display_label.config(text="0")
        else:
            # Truncate if too long
            display_text = self.display_value
            if len(display_text) > MAX_DISPLAY_LENGTH:
                display_text = display_text[-MAX_DISPLAY_LENGTH:]
            self.display_label.config(text=display_text)

    def run(self):
        """Start the application event loop."""
        self.mainloop()
