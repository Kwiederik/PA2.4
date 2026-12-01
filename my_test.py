import pytest

from max_even_squared import max_even_squared   #import the function to be tested

def test_regular_case():                                
    assert max_even_squared([1, 2, 3, 4]) == 16            

def test_no_even_numbers():
    try:
        max_even_squared([1, 3, 5])
        assert False, "Expected an exception but none was raised"
    except ValueError as e:
        assert "no even numbers found" in str(e)

def test_no_even_numbers():
    with pytest.raises(ValueError):
        max_even_squared([1, 3, 5])


def test_non_list_object():
    with pytest.raises(TypeError):
        max_even_squared("apple")


def test_non_integer_in_list():
    with pytest.raises(TypeError):
        max_even_squared([1, 3, "apple"])


def test_empty_list():
    with pytest.raises(ValueError):
        max_even_squared([])