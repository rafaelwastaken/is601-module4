"""Tests for the Calculator class (operations, history, input parsing)."""

import pytest

from app.calculator import Calculator


# ======================================================================
# Core operations & history
# ======================================================================

class TestCalculatorOperations:
    """Verify perform(), history helpers, and last-calculation access."""

    def test_perform_returns_result(self):
        calc = Calculator()
        assert calc.perform("add", 2, 3) == 5

    def test_perform_appends_to_history(self):
        calc = Calculator()
        calc.perform("add", 1, 2)
        assert len(calc.history) == 1

    def test_get_history_returns_copy(self):
        calc = Calculator()
        calc.perform("multiply", 3, 4)
        history = calc.get_history()
        history.clear()  # mutate the copy
        assert len(calc.history) == 1  # original untouched

    def test_clear_history(self):
        calc = Calculator()
        calc.perform("add", 1, 1)
        calc.clear_history()
        assert len(calc.history) == 0

    def test_get_last_calculation_empty(self):
        calc = Calculator()
        assert calc.get_last_calculation() is None

    def test_get_last_calculation_nonempty(self):
        calc = Calculator()
        calc.perform("add", 1, 2)
        calc.perform("subtract", 10, 3)
        last = calc.get_last_calculation()
        assert last is not None
        assert last.result == 7


# ======================================================================
# Input parsing
# ======================================================================

class TestParseInput:
    """Validate parse_input with correct and incorrect inputs."""

    def test_valid(self):
        op, a, b = Calculator.parse_input("add 3 4")
        assert (op, a, b) == ("add", 3.0, 4.0)

    def test_case_insensitive(self):
        op, a, b = Calculator.parse_input("MULTIPLY 2 5")
        assert op == "multiply"

    def test_too_few_parts(self):
        with pytest.raises(ValueError, match="Expected format"):
            Calculator.parse_input("add 1")

    def test_too_many_parts(self):
        with pytest.raises(ValueError, match="Expected format"):
            Calculator.parse_input("add 1 2 3")

    def test_unknown_operation(self):
        with pytest.raises(ValueError, match="Unknown operation"):
            Calculator.parse_input("power 2 3")

    def test_non_numeric_operands(self):
        with pytest.raises(ValueError, match="Invalid number"):
            Calculator.parse_input("add abc def")

    def test_one_non_numeric_operand(self):
        with pytest.raises(ValueError, match="Invalid number"):
            Calculator.parse_input("add 1 xyz")

    @pytest.mark.parametrize("user_input, expected_op, expected_a, expected_b", [
        ("add 0 0", "add", 0.0, 0.0),
        ("subtract -5 3", "subtract", -5.0, 3.0),
        ("divide 7.5 2.5", "divide", 7.5, 2.5),
        ("multiply 1e2 2", "multiply", 100.0, 2.0),
    ])
    def test_various_valid_inputs(self, user_input, expected_op, expected_a, expected_b):
        op, a, b = Calculator.parse_input(user_input)
        assert (op, a, b) == (expected_op, expected_a, expected_b)
