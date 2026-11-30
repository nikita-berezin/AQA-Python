import pytest

class TestAPI:
    @pytest.fixture(scope='class')
    def api_client(self):
        return "live_client"