"""Calculation module.

Contains the :class:`Calculation` data holder and the
:class:`CalculationFactory` that maps operation names to functions.
"""

from app.operation import addition, subtraction, multiplication, division


class Calculation:
    """Encapsulates a single arithmetic calculation."""

    def __init__(self, operation_func, a: float, b: float):
        """Create a new Calculation.

        Args:
            operation_func: Callable ``(float, float) -> float``.
            a: First operand.
            b: Second operand.
        """
        self.operation = operation_func
        self.a = a
        self.b = b
        self.result = None

    def execute(self) -> float:
        """Run the operation and store / return the result."""
        self.result = self.operation(self.a, self.b)
        return self.result

    def __repr__(self) -> str:
        """Return a developer-friendly representation."""
        op_name = self.operation.__name__
        if self.result is not None:
            return f"Calculation({op_name}, {self.a}, {self.b} = {self.result})"
        return f"Calculation({op_name}, {self.a}, {self.b})"


class CalculationFactory:
    """Factory that creates :class:`Calculation` instances by name."""

    _operations = {
        "add": addition,
        "subtract": subtraction,
        "multiply": multiplication,
        "divide": division,
    }

    @classmethod
    def create(cls, operation_name: str, a: float, b: float) -> "Calculation":
        """Build a :class:`Calculation` for the requested operation.

        Args:
            operation_name: One of *add*, *subtract*, *multiply*, *divide*.
            a: First operand.
            b: Second operand.

        Returns:
            A ready-to-execute :class:`Calculation`.

        Raises:
            ValueError: If *operation_name* is not recognised.
        """
        op_func = cls._operations.get(operation_name)
        if op_func is None:
            raise ValueError(f"Unknown operation: {operation_name}")
        return Calculation(op_func, a, b)

    @classmethod
    def get_available_operations(cls) -> list:
        """Return the list of supported operation names."""
        return list(cls._operations.keys())
