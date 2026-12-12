import pytest

BASE_URL = "https://restful-booker.herokuapp.com"


class Booker:

    def __init__(self):
        self.BASE_URL = BASE_URL

    def booker_ping(self):
        return f"{self.BASE_URL}/ping"

    def booker_auth(self):
        return f"{self.BASE_URL}/auth"
