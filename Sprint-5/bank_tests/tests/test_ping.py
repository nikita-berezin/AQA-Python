import pytest

import requests


def test_ping(booker):
    url = booker.booker_ping()
    assert requests.get(url).status_code == 201
    assert requests.get(url).text == "Created"
