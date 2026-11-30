import pytest


@pytest.fixture
def default_user_data():
    return {
        "username": "guest",
        "is_active": False,
    }

