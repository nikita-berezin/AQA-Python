import pytest

call_log = []


@pytest.fixture(scope="session")
def db_connection():
    call_log.append(1)

    return "connection_string"


def test_users(db_connection):
    assert call_log == [1]


def test_products(db_connection):
    assert db_connection == "connection_string"
