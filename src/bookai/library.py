from bookai.book import Book
from bookai.library_member import LibraryMember


class Library:
    """Une collection de livres et de membres."""

    def __init__(self) -> None:
        self._books: list[Book] = []
        self._members: list[LibraryMember] = []

    @property
    def books(self) -> list[Book]:
        return self._books

    @property
    def members(self) -> list[LibraryMember]:
        return self._members

    def add_book(self, book: Book) -> None:
        self._books.append(book)

    def add_member(self, member: LibraryMember) -> None:
        self._members.append(member)
