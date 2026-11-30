import pytest


@pytest.fixture(scope="function")
def shopping_cart():
    return []


def test_add_item(shopping_cart):
    shopping_cart.append("apple")
    assert "apple" in shopping_cart


def test_cart_is_initially_empty(shopping_cart):
    assert len(shopping_cart) == 0
