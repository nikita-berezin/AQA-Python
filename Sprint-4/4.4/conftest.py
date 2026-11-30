import pytest


@pytest.fixture
def base_url():
    return "https://api.test.com"


@pytest.fixture
def auth_token():
    return "SECRET_TOKEN_123"


@pytest.fixture(scope="session")
def app_instance():
    return {
        "name": "My Super App",
        "version": "1.0",
    }

@pytest.fixture
def current_user():
    return {
        "user_id": 101,
        "role": "editor"
    }