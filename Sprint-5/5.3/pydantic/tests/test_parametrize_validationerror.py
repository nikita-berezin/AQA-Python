from models import Book
from pydantic import ValidationError
import pytest


@pytest.mark.parametrize(
    "data, expected",
    [
        ({"title": "Python Basics", "author": "Alex", "pages": 200}, None),
        ({"title": "Python Basics", "author": "Alex", "pages": 0}, ValidationError),
        ({"title": "Python Basics", "author": "Alex", "pages": -10}, ValidationError),
        ({"title": "Python Basics", "author": "Alex", "pages": "200"}, ValidationError),
    ],
    ids=["valid_data", "zero_pages", "negative_pages", "string_pages"],
)
def test_book_invalid_pages(data, expected):
    if expected is None:
        book = Book.model_validate(data)

        assert book.title == "Python Basics"
        assert book.author == "Alex"
        assert book.pages == 200

    else:
        with pytest.raises(ValidationError):
            Book.model_validate(data)
