import pytest

def get_size(item):
    return len(item)

@pytest.mark.parametrize("item, expected", [("pytest", 6), ([1, 2, 3, 4], 4), ((), 0)])
def test_get_size(item, expected):
    assert get_size(item) == expected