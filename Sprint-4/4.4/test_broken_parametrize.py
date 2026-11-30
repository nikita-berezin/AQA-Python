import pytest


def is_palindrome(word):
    return word.lower() == word.lower()[::-1]


# ИСПРАВЬТЕ ДАННЫЕ В СПИСКЕ НИЖЕ
@pytest.mark.parametrize(
    "word, expected",
    [
        ("level", True),
        ("stepik", False),  # ОШИБКА ЗДЕСЬ 
        ("Noon", True),
    ],
)
def test_is_palindrome(word, expected):
    assert is_palindrome(word) == expected