import pytest


def subtract(a, b):
    return a - b

@pytest.mark.parametrize("a, b, expected", [(10, 5 ,5), (5, 10, -5), (0,0,0)])
def test_subtraction(a, b, expected):
    assert subtract(a, b) == expected