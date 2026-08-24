import pytest

#Function to test square of a number
def square(n):
    return n ** 2

#Function to test cube of a number
def cube(n):
    return n ** 3

#Function to test fifth power of a number
def fifth_power(n):
    return n ** 5

#Test functions
def test_square():
    assert square(2) == 4, "Test Failed: square(2) should be 4"
    assert square(3) == 9, "Test Failed: square(3) should be 9" 

def test_cube():
    assert cube(2) == 8, "Test Failed: cube(2) should be 8"
    assert cube(3) == 27, "Test Failed: cube(3) should be 27"

def test_fifth_power():
    assert fifth_power(2) == 32, "Test Failed: fifth_power(2) should be 32"
    assert fifth_power(3) == 243, "Test Failed: fifth_power(3) should be 243"

#Test for invalid input
def test_invalid_input():
    with pytest.raises(TypeError):
        square("String")    
