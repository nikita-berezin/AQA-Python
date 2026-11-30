import pytest

@pytest.fixture
def app_config():
    return {
    "url": "http://test.com",
    "debug": False,
}

def test_debug_mode_is_disabled(app_config):
    assert app_config["debug"] is False
