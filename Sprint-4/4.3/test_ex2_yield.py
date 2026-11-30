import pytest
import os


@pytest.fixture
def temp_note():
    # 1. Setup: Создаем файл и пишем текст
    filename = "note.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write("My test note")

    # 2. Yield: Передаем путь к файлу тесту
    yield filename

    # 3. Teardown: Гарантированно удаляем файл
    os.remove(filename)
