import pytest


def validate_age(age):
    if not isinstance(age, int) or isinstance(age, bool):
        raise TypeError("Invalid type")
    return 18 <= age <= 65

@pytest.mark.parametrize("age, expected", [(18, True),
                                         (25, True),
                                         (65, True)])
def test_age(age, expected):
    assert validate_age(age) is expected


@pytest.mark.parametrize("age, expected", [(17, False),
                                         (66, False),
                                         (0, False),
                                         (-1, False)])
def test_invalid_age(age, expected):
    assert validate_age(age) is expected

@pytest.mark.parametrize("age, expected", [("25", TypeError),
                                           (8.5, TypeError),
                                         ("@!#$", TypeError),
                                         ('', TypeError),
                                         (" ", TypeError),
                                         (True, TypeError),
                                         (None, TypeError)])
def test_string_age(age, expected):
    with pytest.raises(expected):
        validate_age(age)
