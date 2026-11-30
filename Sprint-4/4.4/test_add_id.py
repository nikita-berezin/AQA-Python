import pytest

def square(n):
    return n**2

@pytest.mark.parametrize("n, expected_result", [pytest.param(2, 4, id="positive"), pytest.param(-5, 25, id="negative"), pytest.param(0, 0, id="zero")])
def test_square(n, expected_result):
    assert square(n) == expected_result