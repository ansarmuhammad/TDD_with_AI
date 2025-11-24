"""
Test-Driven Development (TDD) - Red Phase
==========================================
Testing Framework: pytest
Run with: pytest test_calculator.py (verbose output enabled by default)
"""

import pytest
import sys
import math

# Configure pytest to run with verbose output by default
def pytest_configure(config):
    """Configure pytest to use verbose output by default"""
    if not config.option.verbose:
        config.option.verbose = 1


from calculator import Calculator


class TestCalculatorBasicOperations:
    """Test suite for basic arithmetic operations"""
    
    def setup_method(self):
        """Setup method to create a calculator instance for each test"""
        self.calc = Calculator()
    
    # Addition Tests
    def test_add_two_positive_numbers(self):
        """Test that adding two positive numbers returns correct sum"""
        result = self.calc.add(2, 3)
        assert result == 5
    
    def test_add_two_negative_numbers(self):
        """Test that adding two negative numbers returns correct sum"""
        result = self.calc.add(-5, -3)
        assert result == -8
    
    def test_add_positive_and_negative_numbers(self):
        """Test that adding positive and negative numbers returns correct sum"""
        result = self.calc.add(10, -4)
        assert result == 6
    
    def test_add_zero_to_number(self):
        """Test that adding zero to a number returns the same number"""
        result = self.calc.add(7, 0)
        assert result == 7
        result = self.calc.add(0, 7)
        assert result == 7
    
    def test_add_decimal_numbers(self):
        """Test that adding decimal numbers returns correct sum with precision"""
        result = self.calc.add(1.5, 2.3)
        assert result == pytest.approx(3.8)
        result = self.calc.add(0.1, 0.2)
        assert result == pytest.approx(0.3)
    
    # Subtraction Tests
    def test_subtract_two_positive_numbers(self):
        """Test that subtracting two positive numbers returns correct difference"""
        result = self.calc.subtract(10, 3)
        assert result == 7
    
    def test_subtract_negative_from_positive(self):
        """Test that subtracting negative from positive adds the values"""
        result = self.calc.subtract(5, -3)
        assert result == 8
    
    def test_subtract_larger_from_smaller(self):
        """Test that subtracting larger from smaller returns negative result"""
        result = self.calc.subtract(3, 10)
        assert result == -7
    
    def test_subtract_number_from_itself(self):
        """Test that subtracting a number from itself returns zero"""
        result = self.calc.subtract(42, 42)
        assert result == 0
    
    def test_subtract_decimal_numbers(self):
        """Test that subtracting decimal numbers returns correct difference"""
        result = self.calc.subtract(5.5, 2.3)
        assert result == pytest.approx(3.2)
    
    # Multiplication Tests
    def test_multiply_two_positive_numbers(self):
        """Test that multiplying two positive numbers returns correct product"""
        result = self.calc.multiply(4, 5)
        assert result == 20
    
    def test_multiply_positive_and_negative(self):
        """Test that multiplying positive and negative returns negative product"""
        result = self.calc.multiply(6, -3)
        assert result == -18
        result = self.calc.multiply(-6, 3)
        assert result == -18
    
    def test_multiply_two_negative_numbers(self):
        """Test that multiplying two negative numbers returns positive product"""
        result = self.calc.multiply(-4, -5)
        assert result == 20
    
    def test_multiply_by_zero(self):
        """Test that multiplying by zero returns zero"""
        result = self.calc.multiply(100, 0)
        assert result == 0
        result = self.calc.multiply(0, 100)
        assert result == 0
    
    def test_multiply_by_one(self):
        """Test that multiplying by one returns the same number"""
        result = self.calc.multiply(42, 1)
        assert result == 42
        result = self.calc.multiply(1, 42)
        assert result == 42
    
    def test_multiply_decimal_numbers(self):
        """Test that multiplying decimal numbers returns correct product"""
        result = self.calc.multiply(2.5, 4.0)
        assert result == pytest.approx(10.0)
        result = self.calc.multiply(0.1, 0.1)
        assert result == pytest.approx(0.01)
    
    # Division Tests
    def test_divide_two_positive_numbers(self):
        """Test that dividing two positive numbers returns correct quotient"""
        result = self.calc.divide(10, 2)
        assert result == 5
    
    def test_divide_negative_by_positive(self):
        """Test that dividing negative by positive returns negative quotient"""
        result = self.calc.divide(-20, 4)
        assert result == -5
    
    def test_divide_two_negative_numbers(self):
        """Test that dividing two negative numbers returns positive quotient"""
        result = self.calc.divide(-20, -4)
        assert result == 5
    
    def test_divide_number_by_itself(self):
        """Test that dividing a number by itself returns one"""
        result = self.calc.divide(7, 7)
        assert result == 1
        result = self.calc.divide(-7, -7)
        assert result == 1
    
    def test_divide_zero_by_number(self):
        """Test that dividing zero by any number returns zero"""
        result = self.calc.divide(0, 5)
        assert result == 0
        result = self.calc.divide(0, -5)
        assert result == 0
    
    def test_divide_decimal_numbers(self):
        """Test that dividing decimal numbers returns correct quotient"""
        result = self.calc.divide(7.5, 2.5)
        assert result == pytest.approx(3.0)
        result = self.calc.divide(1.0, 3.0)
        assert result == pytest.approx(0.333333, rel=1e-5)
    
    def test_divide_with_non_terminating_decimal(self):
        """Test division that results in non-terminating decimal"""
        result = self.calc.divide(10, 3)
        assert result == pytest.approx(3.333333, rel=1e-5)


class TestCalculatorEdgeCases:
    """Test suite for edge cases and error handling"""
    
    def setup_method(self):
        """Setup method to create a calculator instance for each test"""
        self.calc = Calculator()
    
    def test_divide_by_zero_raises_exception(self):
        """Test that dividing by zero raises appropriate exception"""
        with pytest.raises(ZeroDivisionError) as excinfo:
            self.calc.divide(10, 0)
        assert "division by zero" in str(excinfo.value).lower()
    
    def test_divide_negative_by_zero_raises_exception(self):
        """Test that dividing negative number by zero raises exception"""
        with pytest.raises(ZeroDivisionError):
            self.calc.divide(-10, 0)
    
    def test_very_large_number_addition(self):
        """Test addition with very large numbers"""
        large_num = sys.maxsize
        result = self.calc.add(large_num, 1)
        assert result == large_num + 1
    
    def test_very_small_number_subtraction(self):
        """Test subtraction with very small (large negative) numbers"""
        small_num = -sys.maxsize
        result = self.calc.subtract(small_num, 1)
        assert result == small_num - 1
    
    def test_infinity_handling_in_division(self):
        """Test handling of infinity in division operations"""
        result = self.calc.divide(float('inf'), 2)
        assert result == float('inf')
        result = self.calc.divide(2, float('inf'))
        assert result == 0
    
    def test_nan_handling(self):
        """Test handling of NaN (Not a Number) values"""
        result = self.calc.add(float('nan'), 5)
        assert math.isnan(result)


class TestCalculatorInputValidation:
    """Test suite for input validation"""
    
    def setup_method(self):
        """Setup method to create a calculator instance for each test"""
        self.calc = Calculator()
    
    def test_add_with_string_input_raises_exception(self):
        """Test that adding with string input raises TypeError"""
        with pytest.raises(TypeError) as excinfo:
            self.calc.add("5", 3)
        assert "unsupported operand type" in str(excinfo.value).lower()
    
    def test_subtract_with_none_input_raises_exception(self):
        """Test that subtracting with None input raises TypeError"""
        with pytest.raises(TypeError):
            self.calc.subtract(10, None)
        with pytest.raises(TypeError):
            self.calc.subtract(None, 10)
    
    def test_multiply_with_list_input_raises_exception(self):
        """Test that multiplying with list input raises TypeError"""
        with pytest.raises(TypeError):
            self.calc.multiply([1, 2], 3)
    
    def test_divide_with_dictionary_input_raises_exception(self):
        """Test that dividing with dictionary input raises TypeError"""
        with pytest.raises(TypeError):
            self.calc.divide(10, {'value': 2})
    
    def test_operations_with_boolean_values(self):
        """Test that operations handle boolean values correctly (True=1, False=0)"""
        result = self.calc.add(True, True)
        assert result == 2
        result = self.calc.multiply(5, True)
        assert result == 5
        result = self.calc.multiply(5, False)
        assert result == 0

if __name__ == "__main__":
    #print("\n" + "="*70)
    print("TDD Red Phase - Tests Written Before Implementation")
    print("="*70)
    print("\nThese tests are intentionally failing.")
    print("This is the CORRECT behavior for Test-Driven Development.")
    print("\nNext steps:")
    print("1. Create the Calculator class with minimal implementation")
    print("2. Run tests to see them fail with actual assertion errors")
    print("3. Implement each method to make tests pass (Green phase)")
    print("4. Refactor the code while keeping tests green")
    print("\nTo run tests when implementation exists:")
    print("  pytest test_calculator.py")
    #print("="*70 + "\n")