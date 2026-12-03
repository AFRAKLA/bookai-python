class Book:
    """Un livre identifié par son ISBN, empruntable une fois à la fois."""

    def __init__(self, title: str, author: str, year: int, isbn: str) -> None:
        self._title = title
        self._author = author
        self._year = year
        self._isbn = isbn
        self._is_available = True

    @property
    def title(self) -> str:
        return self._title

    @property
    def author(self) -> str:
        return self._author

    @property
    def year(self) -> int:
        return self._year

    @property
    def isbn(self) -> str:
        return self._isbn

    @property
    def is_available(self) -> bool:
        return self._is_available

    def borrow(self) -> None:
        self._is_available = False

    def return_book(self) -> None:
        self._is_available = True
