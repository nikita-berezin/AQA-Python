from models import Book

def test_book_valid_data(book_valid_data):
    book = Book.model_validate(book_valid_data)

    assert book.title == "Python Basics"
    assert book.author == "Alex"
    assert book.pages == 200