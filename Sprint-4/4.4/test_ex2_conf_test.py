import pytest

def test_api_request(auth_token):
    assert auth_token == "SECRET_TOKEN_123"
