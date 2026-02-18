"""Entry point for the calculator application."""

from app.calculator import Calculator


def main():
    """Create a Calculator and start the interactive REPL."""
    calculator = Calculator()
    calculator.repl()


if __name__ == "__main__":  # pragma: no cover
    main()
