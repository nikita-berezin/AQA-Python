import pytest

def square(n):
    return n**2

@pytest.mark.parametrize("n, expected_result", [(2, 4), (5, 25), (-3, 9),],)
def test_square(n, expected_result):
    assert square(n) == expected_result