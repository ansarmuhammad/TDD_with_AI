# calculator.py
import math


class Calculator:
    """
    A class to perform basic arithmetic operations, designed to pass
    the comprehensive test suite (test_calculator.py).
    """

    def _validate_operands(self, a, b):
        """
        Internal method to check if both operands are valid numeric types
        (int, float, bool). Raises TypeError for other types.
        """
        # Checks if operands are int, float, or bool.
        # Booleans are allowed as they are numeric (0/1) in Python, but
        # other types like strings, lists, dicts, and None are not.
        if not isinstance(a, (int, float, bool)) or not isinstance(b, (int, float, bool)):
            # This check is sufficient to cover the cases tested for TypeError
            # including string, None, list, and dict inputs.
            raise TypeError("unsupported operand type(s) for operation: 'Calculator' and '{}' or '{}'".format(
                type(a).__name__, type(b).__name__))

    def add(self, a, b):
        """Returns the sum of two numbers."""
        self._validate_operands(a, b)
        return a + b

    def subtract(self, a, b):
        """Returns the difference between two numbers (a - b)."""
        self._validate_operands(a, b)
        return a - b

    def multiply(self, a, b):
        """Returns the product of two numbers."""
        self._validate_operands(a, b)
        return a * b

    def divide(self, a, b):
        """
        Returns the quotient of two numbers (a / b).
        Raises ZeroDivisionError if the divisor (b) is zero.
        Handles infinity and NaN as per standard float division rules.
        """
        self._validate_operands(a, b)

        if b == 0:
            # Explicitly check for division by zero to raise the required exception
            raise ZeroDivisionError("division by zero")

        # Python's standard division handles inf/inf, number/inf, inf/number,
        # inf/-inf, and nan inputs correctly, fulfilling the edge case tests.
        return a / b