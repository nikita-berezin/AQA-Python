import pytest



@pytest.fixture
def transaction_data():
    call_log = []
    call_log.append(1)

    return {'id': call_log[0]}

def test_one(transaction_data):
    assert transaction_data == {'id': 1}
def test_two(transaction_data):
    assert transaction_data == {'id': 1}