"""
SplitSmart - Main Entry Point

To run the application:
    python main.py

This file is kept minimal - just imports and runs the app.
All logic is in src/ packages (follows SRP).
"""

from src.app import SplitSmartApp


def main():
    """Entry point function"""
    app = SplitSmartApp()
    app.run()


if __name__ == "__main__":
    main()