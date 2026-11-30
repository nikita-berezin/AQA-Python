import pytest


@pytest.fixture
def product_item():
    return {
        "name": "Laptop",
        "price": 1500,
        "in_stock": True,
    }

def test_product_in_stock(product_item):
    assert product_item["in_stock"] is True