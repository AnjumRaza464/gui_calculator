"""Main entry point for the calculator application."""

import sys
from pathlib import Path

# Add src directory to path so imports work
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.gui.app import CalculatorApp


if __name__ == "__main__":
    app = CalculatorApp()
    app.run()
