import pytest


@pytest.fixture(scope="session")
def test_database():
    yield {
        "status": "connected",
    }
    print("Closing database connection...")
