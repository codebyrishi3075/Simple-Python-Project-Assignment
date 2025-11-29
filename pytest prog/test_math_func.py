
# Import the module containing the functions we want to test
from math_func import add, subtract
from pytest import approx

# --- Tests for the 'add' function ---

def test_add_positive_numbers():
    
    # The assert statement is the core of any unit test.
    # It checks if the actual result matches the expected result.
    assert add(5, 3) == 8

def test_add_negative_numbers():
   
    assert add(-5, -3) == -8

def test_add_mixed_numbers():
   
    assert add(10, -4) == 6
    assert add(-10, 4) == -6

def test_add_floating_point():
    
    assert add(1.5, 2.5) == 4.0
    assert add(0.1, 0.2) == approx(0.3)

def test_add_with_zero():
    
    assert add(7, 0) == 7
    assert add(0, -9) == -9


def test_subtract_positive_numbers():
  
    assert subtract(10, 3) == 7

def test_subtract_result_is_negative():
    
    assert subtract(5, 12) == -7