import pytest

@pytest.fixture
def event_tracker():
    event_log = []
    event_log.append("SETUP")

    yield "test_running"

    event_log.append("TEARDOWN")