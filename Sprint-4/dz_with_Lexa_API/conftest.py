import pytest

from Class_Booker import Booker

@pytest.fixture
def booker():
    return Booker()