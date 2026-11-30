import pytest

SHARED_CACHE = {}

@pytest.fixture
def clean_cache():

    yield

    SHARED_CACHE.clear()