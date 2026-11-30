import pytest


@pytest.fixture
def user_account():
    return {
        "name": "test_user",
        "balance": 100,
    }
