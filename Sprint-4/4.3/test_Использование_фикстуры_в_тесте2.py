import pytest

@pytest.fixture
def http_headers():
    return {
        "Content-Type": "application/json",
        "Authorization": "Bearer some_token"
    }

def test_content_type_header(http_headers):
    assert http_headers["Content-Type"] == "application/json"