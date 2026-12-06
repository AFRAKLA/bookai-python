from bookai.book import Book
from bookai.library import Library


def test_search_book_by_title_ignores_case() -> None:
    library = Library()
    book = Book("Domain-Driven Design", "Eric Evans", 2003, "0321125215")
    other_book = Book("Test-Driven Development", "Kent Beck", 2002, "9780321146533")
    library.add_book(book)
    library.add_book(other_book)

    assert library.search_book_by_title("domain-driven design") == [book]


def test_search_book_by_title_returns_empty_list_when_title_is_absent() -> None:
    library = Library()
    library.add_book(Book("Domain-Driven Design", "Eric Evans", 2003, "0321125215"))

    assert library.search_book_by_title("Eric Evans") == []
