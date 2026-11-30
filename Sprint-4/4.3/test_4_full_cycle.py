import pytest


@pytest.fixture
def api_response():
    return {
        "status_code": 200,
        "data": "Success",
    }

def test_api_status_code(api_response):
    assert api_response["status_code"] == 200