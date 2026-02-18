"""Arithmetic operations module.

Provides basic arithmetic functions: addition, subtraction,
multiplication, and division.
"""


def addition(a: float, b: float) -> float:
    """Return the sum of *a* and *b*."""
    return a + b


def subtraction(a: float, b: float) -> float:
    """Return the difference *a* − *b*."""
    return a - b


def multiplication(a: float, b: float) -> float:
    """Return the product of *a* and *b*."""
    return a * b


def division(a: float, b: float) -> float:
    """Return the quotient *a* / *b*.

    Uses the **LBYL** (Look Before You Leap) pattern: the divisor is
    checked *before* the division is attempted so that a clear error
    message can be raised instead of a generic ``ZeroDivisionError``.

    Raises:
        ValueError: If *b* is zero.
    """
    # LBYL – validate the divisor before performing the operation
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b
