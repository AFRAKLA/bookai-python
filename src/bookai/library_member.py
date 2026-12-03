from bookai.book import Book


class LibraryMember:
    """Un membre de la bibliothèque et les livres qu'il a empruntés."""

    def __init__(self, member_id: str, name: str, email: str) -> None:
        self._member_id = member_id
        self._name = name
        self._email = email
        self._borrowed_books: list[Book] = []

    @property
    def member_id(self) -> str:
        return self._member_id

    @property
    def name(self) -> str:
        return self._name

    @property
    def email(self) -> str:
        return self._email

    @property
    def borrowed_books(self) -> list[Book]:
        return self._borrowed_books

    def borrow_book(self, book: Book) -> None:
        self._borrowed_books.append(book)
        book.borrow()

    def return_book(self, book: Book) -> None:
        self._borrowed_books.remove(book)
        book.return_book()
