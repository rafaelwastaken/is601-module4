"""Parameterized tests for Calculation and CalculationFactory."""

import pytest

from app.operation import addition, subtraction, multiplication, division
from app.calculation import Calculation, CalculationFactory


# ======================================================================
# Calculation
# ======================================================================

class TestCalculation:
    """Tests for the Calculation class."""

    @pytest.mark.parametrize("op_func, a, b, expected", [
        (addition, 2, 3, 5),
        (subtraction, 10, 4, 6),
        (multiplication, 3, 7, 21),
        (division, 9, 3, 3.0),
        (addition, -1, -1, -2),
        (multiplication, 0, 99, 0),
    ])
    def test_execute(self, op_func, a, b, expected):
        """execute() computes and stores the correct result."""
        calc = Calculation(op_func, a, b)
        assert calc.execute() == expected
        assert calc.result == expected

    def test_repr_before_execute(self):
        """repr shows operands only when result has not been computed."""
        calc = Calculation(addition, 1, 2)
        assert repr(calc) == "Calculation(addition, 1, 2)"

    def test_repr_after_execute(self):
        """repr includes the result once execute() has been called."""
        calc = Calculation(subtraction, 5, 3)
        calc.execute()
        assert repr(calc) == "Calculation(subtraction, 5, 3 = 2)"

    def test_execute_division_by_zero(self):
        """execute() propagates ValueError for division by zero."""
        calc = Calculation(division, 1, 0)
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            calc.execute()


# ======================================================================
# CalculationFactory
# ======================================================================

class TestCalculationFactory:
    """Tests for the CalculationFactory."""

    @pytest.mark.parametrize("op_name, a, b, expected", [
        ("add", 1, 2, 3),
        ("subtract", 5, 3, 2),
        ("multiply", 4, 3, 12),
        ("divide", 10, 2, 5.0),
    ])
    def test_create_valid(self, op_name, a, b, expected):
        """create() builds a working Calculation for known operations."""
        calc = CalculationFactory.create(op_name, a, b)
        assert calc.execute() == expected

    def test_create_unknown_operation(self):
        """create() raises ValueError for an unrecognised name."""
        with pytest.raises(ValueError, match="Unknown operation"):
            CalculationFactory.create("power", 2, 3)

    def test_get_available_operations(self):
        """get_available_operations() lists every supported name."""
        ops = CalculationFactory.get_available_operations()
        assert set(ops) == {"add", "subtract", "multiply", "divide"}
