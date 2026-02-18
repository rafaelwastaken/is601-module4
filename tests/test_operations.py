"""Parameterized tests for arithmetic operations."""

import pytest

from app.operation import addition, subtraction, multiplication, division


# ---------------------------------------------------------------------------
# Addition
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("a, b, expected", [
    (1, 1, 2),
    (0, 0, 0),
    (-1, 1, 0),
    (1.5, 2.5, 4.0),
    (-3, -7, -10),
])
def test_addition(a, b, expected):
    """addition(a, b) returns the correct sum."""
    assert addition(a, b) == expected


# ---------------------------------------------------------------------------
# Subtraction
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("a, b, expected", [
    (5, 3, 2),
    (0, 0, 0),
    (-1, 1, -2),
    (1.5, 0.5, 1.0),
    (-3, -7, 4),
])
def test_subtraction(a, b, expected):
    """subtraction(a, b) returns the correct difference."""
    assert subtraction(a, b) == expected


# ---------------------------------------------------------------------------
# Multiplication
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 6),
    (0, 100, 0),
    (-1, 5, -5),
    (1.5, 4, 6.0),
    (-2, -3, 6),
])
def test_multiplication(a, b, expected):
    """multiplication(a, b) returns the correct product."""
    assert multiplication(a, b) == expected


# ---------------------------------------------------------------------------
# Division
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("a, b, expected", [
    (6, 3, 2.0),
    (5, 2, 2.5),
    (-6, 3, -2.0),
    (7, 2, 3.5),
    (0, 1, 0.0),
])
def test_division(a, b, expected):
    """division(a, b) returns the correct quotient."""
    assert division(a, b) == expected


def test_division_by_zero():
    """division(a, 0) raises ValueError."""
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        division(1, 0)
