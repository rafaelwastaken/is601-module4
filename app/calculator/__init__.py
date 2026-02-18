"""Calculator module.

Provides the :class:`Calculator` class which manages a history of
calculations and exposes a REPL for interactive use.
"""

from typing import List, Optional

from app.calculation import Calculation, CalculationFactory


class Calculator:
    """Interactive calculator with computation history."""

    def __init__(self):
        """Initialise the calculator with an empty history."""
        self.history: List[Calculation] = []

    # ------------------------------------------------------------------
    # Core operations
    # ------------------------------------------------------------------

    def perform(self, operation: str, a: float, b: float) -> float:
        """Execute *operation* on *a* and *b*, store in history, return result."""
        calc = CalculationFactory.create(operation, a, b)
        result = calc.execute()
        self.history.append(calc)
        return result

    # ------------------------------------------------------------------
    # History helpers
    # ------------------------------------------------------------------

    def get_history(self) -> List[Calculation]:
        """Return a shallow copy of the calculation history."""
        return list(self.history)

    def clear_history(self) -> None:
        """Remove all calculations from the history."""
        self.history.clear()

    def get_last_calculation(self) -> Optional[Calculation]:
        """Return the most recent calculation, or ``None`` if empty."""
        if self.history:
            return self.history[-1]
        return None

    # ------------------------------------------------------------------
    # Input parsing  (demonstrates both LBYL and EAFP)
    # ------------------------------------------------------------------

    @staticmethod
    def parse_input(user_input: str) -> tuple:
        """Parse ``'<operation> <num1> <num2>'`` into a validated tuple.

        Error-handling strategy
        -----------------------
        * **LBYL** – the operation name is validated against the known
          list *before* any further processing.
        * **EAFP** – operand conversion is attempted inside a
          ``try / except`` block; failure is handled after the fact.

        Returns:
            ``(operation, a, b)``

        Raises:
            ValueError: On malformed input, unknown operation, or
                        non-numeric operands.
        """
        parts = user_input.strip().split()
        if len(parts) != 3:
            raise ValueError(
                "Expected format: <operation> <number1> <number2>"
            )

        operation = parts[0].lower()

        # LBYL – check validity before proceeding
        available = CalculationFactory.get_available_operations()
        if operation not in available:
            raise ValueError(
                f"Unknown operation '{operation}'. "
                f"Available: {', '.join(available)}"
            )

        # EAFP – attempt conversion, catch failure
        try:
            a = float(parts[1])
            b = float(parts[2])
        except ValueError:
            raise ValueError(
                f"Invalid number(s): '{parts[1]}' and/or '{parts[2]}' "
                f"must be numeric."
            ) from None

        return operation, a, b

    # ------------------------------------------------------------------
    # REPL
    # ------------------------------------------------------------------

    def repl(self) -> None:  # pragma: no cover
        """Start the Read-Eval-Print Loop."""
        print("Calculator REPL - Type 'help' for instructions, 'exit' to quit.")
        while True:
            try:
                user_input = input(">>> ").strip()
            except (EOFError, KeyboardInterrupt):
                break

            if not user_input:
                continue

            command = user_input.lower()

            if command == "exit":
                break
            if command == "help":
                self._print_help()
                continue
            if command == "history":
                self._print_history()
                continue
            if command == "clear":
                self.clear_history()
                print("History cleared.")
                continue

            try:
                operation, a, b = self.parse_input(user_input)
                result = self.perform(operation, a, b)
                print(f"Result: {result}")
            except ValueError as e:
                print(f"Error: {e}")

    # ------------------------------------------------------------------
    # Display helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _print_help() -> None:  # pragma: no cover
        """Display usage information."""
        print("Available commands:")
        print("  <operation> <num1> <num2>  - Perform a calculation")
        print("  Operations: add, subtract, multiply, divide")
        print("  help    - Show this help message")
        print("  history - Show calculation history")
        print("  clear   - Clear calculation history")
        print("  exit    - Exit the calculator")

    def _print_history(self) -> None:  # pragma: no cover
        """Display the calculation history."""
        if not self.history:
            print("No calculations in history.")
        else:
            for i, calc in enumerate(self.history, 1):
                print(f"  {i}. {calc}")
