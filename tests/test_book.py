from bookai import Book, Library, LibraryMember


def make_book() -> Book:
    return Book("Dune", "Frank Herbert", 1965, "978-0441013593")


def test_new_book_is_available() -> None:
    assert make_book().is_available


def test_borrow_and_return_book() -> None:
    book = make_book()
    book.borrow()
    assert not book.is_available
    book.return_book()
    assert book.is_available


def test_member_borrows_and_returns_book() -> None:
    member = LibraryMember("m1", "Ada", "ada@example.com")
    book = make_book()

    member.borrow_book(book)
    assert member.borrowed_books == [book]
    assert not book.is_available

    member.return_book(book)
    assert member.borrowed_books == []
    assert book.is_available


def test_library_collects_books_and_members() -> None:
    library = Library()
    book = make_book()
    member = LibraryMember("m1", "Ada", "ada@example.com")

    library.add_book(book)
    library.add_member(member)

    assert library.books == [book]
    assert library.members == [member]
