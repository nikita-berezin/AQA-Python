import pytest

SESSIONS = []


@pytest.fixture
def active_session():
    session_id = "session_123"
    SESSIONS.append(session_id)
    print(f"\n[SETUP] Сессия добавлена. Список сейчас: {SESSIONS}")

    yield session_id

    SESSIONS.clear()
    print(f"[TEARDOWN] Список очищен. Список сейчас: {SESSIONS}")

# --- Тест для проверки ---
def test_session_flow(active_session):
    # Проверяем, что до теста список НЕ пустой
    assert len(SESSIONS) == 1
    print(f"[TEST] Внутри теста список: {SESSIONS}")
    assert active_session == "session_123"

# --- Тест для проверки очистки после ---
def test_after_cleanup():
    # Этот тест не использует фикстуру, но запускается после первого
    # Проверяем, что предыдущая фикстура очистила список
    print(f"[AFTER] После первого теста список: {SESSIONS}")
    assert SESSIONS == []  # Должно быть пусто!
