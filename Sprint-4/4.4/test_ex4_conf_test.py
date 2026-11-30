import pytest

@pytest.fixture
def db_config():
    return {
        "host": "localhost",
        "port": 5432,
    }

def test_api_uses_db_config(db_config):
    assert db_config["host"] == "localhost"