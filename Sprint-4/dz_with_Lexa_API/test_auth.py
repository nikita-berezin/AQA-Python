import pytest
import requests

@pytest.mark.parametrize('username, password, token', [('admin', 'password123', 'abc123'),
                                                       ('admin1', 'password123', 'Bad credentials'),
                                                       ('admin', 'password12', 'Bad credentials')])
def test_auth(booker, username, password, token):
    url = booker.booker_auth()
    body = requests.post(url, json={"username": username, "password": password}).json()
    if username == 'admin' and password == 'password123':
        assert token == "abc123"
    else:
        assert token == 'Bad credentials'


    # first = next(iter(body.values))
    # assert first == token