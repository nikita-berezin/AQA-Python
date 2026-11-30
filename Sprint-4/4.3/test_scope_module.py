import pytest

@pytest.fixture(scope='module')
def config_data():
    return {
    "env": "test",
}