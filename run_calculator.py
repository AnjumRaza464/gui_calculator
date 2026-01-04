#!/usr/bin/env python3
"""
Calculator Application Launcher

Run this script from the project root directory:
    python run_calculator.py
"""

import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from src.gui.app import CalculatorApp


def main():
    """Launch the calculator application."""
    print("=" * 50)
    print("Calculator Application")
    print("=" * 50)
    print("\nLaunching GUI...")

    try:
        app = CalculatorApp()
        print("[OK] Application loaded successfully")
        print("[OK] Window opened")
        print("\nUsage:")
        print("  - Click number buttons (0-9) to enter values")
        print("  - Click operators (+, -, ×, ÷) to perform operations")
        print("  - Click = to calculate")
        print("  - Click C to clear")
        print("\nClose the window to exit.")
        print("=" * 50 + "\n")

        app.run()

    except Exception as e:
        print(f"\n[ERROR] Error launching calculator: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
