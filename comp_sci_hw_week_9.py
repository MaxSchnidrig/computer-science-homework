class Book:
    def __init__(self, title, author, year):
        self._title = title
        self._author = author
        self._year = year
        self._is_borrowed = False

    def get_title(self):
        return self._title

    def is_borrowed(self):
        return self._is_borrowed

    def set_borrowed(self, status):
        self._is_borrowed = status

    def show(self):
        if self._is_borrowed:
            status = "Borrowed"
        else:
            status = "Available"
        print(f"{self._title} by {self._author} ({self._year}) - {status}")


class Library:
    def __init__(self, name):
        self._name = name
        self._books = []

    def add_book(self, book):
        self._books.append(book)


library = Library("BIS")
library.add_book(Book("Born a Crime", "Trevor Noah", 2016))
library.add_book(Book("Harry Potter 1", "J. K. Rowling", 1997))
library.add_book(Book("The Hobbit", "J.R.R. Tolkien", 1937))
