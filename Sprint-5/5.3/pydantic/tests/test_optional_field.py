from models import Book
import pytest


@pytest.mark.parametrize(
    "data",
    [
        ({"title": "Python Basics", "author": "Alex", "pages": 200, "description": ""}),
        (
            {
                "title": "Python Basics",
                "author": "Alex",
                "pages": 200,
                "description": "Hard",
            }
        ),
        (
            {
                "title": "Python Basics",
                "author": "Alex",
                "pages": 200,
                "description": None,
            }
        ),
    ],
    ids=["without_description", "string_description", "None_description"],
)

def test_book_optional_field(data):
        book = Book.model_validate(data)

        assert book.title == "Python Basics"
        assert book.author == "Alex"
        assert book.pages == 200
        assert book.description == data.get("description")
