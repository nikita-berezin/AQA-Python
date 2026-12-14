import pytest
from class_Booker import Booker


BASE_URL = 'https://restful-booker.herokuapp.com'

@pytest.fixture
def home_page():
    return BASE_URL

@pytest.fixture
def booker():
    return Booker()