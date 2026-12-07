def validate_age(age):
    if not isinstance(age, int):
        raise TypeError("Invalid type")
    return 18 <= age <= 65

def test_age():
    assert validate_age(1)
    assert validate_age(25)
    assert validate_age(65)

def test_invalid_age():
    assert validate_age(17) == False
    assert validate_age(66) == False

def test_string_age():
    try:
        validate_age("25")
    except TypeError:
        pass