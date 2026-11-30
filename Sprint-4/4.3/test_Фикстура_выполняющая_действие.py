import pytest

class Order:
    def __init__(self):
        self.items = []

    def add_item(self, name_item):
        self.items.append(name_item)

@pytest.fixture
def order_with_items():
    order = Order()
    order.add_item("sword")
    order.add_item("shield")

    return order

def test_order_items(order_with_items):
    assert len(order_with_items.items) == 2
    assert order_with_items.items == ["sword", "shield"]
