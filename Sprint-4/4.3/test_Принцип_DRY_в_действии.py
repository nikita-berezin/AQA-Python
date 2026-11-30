import pytest


@pytest.fixture
def sample_order():
    return {
        "order_id": 42,
        "amount": 99.90,
        "currency": "USD",
    }

def test_order_id(sample_order):
    assert sample_order["order_id"] == 42

def test_order_currency(sample_order):
    assert sample_order["currency"] == "USD"