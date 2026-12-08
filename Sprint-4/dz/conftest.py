import pytest

import requests

@pytest.fixture
def get_token():
    response = requests.post()