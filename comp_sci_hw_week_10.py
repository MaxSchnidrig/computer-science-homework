class Book:
    def __init__(self, title, author, year):
        self._title = title
        self._author = author
        self._year = year
        self._is_borrowed = False

    def get_title(self):
        return self._title

    def get_author(self):
        return self._author

    def get_year(self):
        return self._year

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


class Member:
    def __init__(self, name, max_books=3):
        self._name = name
        self._max_books = max_books
        self._borrowed_books = []

    def get_name(self):
        return self._name

    def get_borrowed_books(self):
        return self._borrowed_books

    def borrow(self, book):
        pass

    def give_back(self, book):
        pass


class Library:
    def __init__(self, name):
        self._name = name
        self._books = []

    def add_book(self, book):
        self._books.append(book)

    def show_books(self):
        if len(self._books) == 0:
            print("The library has no books")
        for i in range(len(self._books)):
            print(i + 1, end=") ")
            self._books[i].show()

    def menu(self, member):
        print("-" * (len(self._name) + 10))
        print(f"{self._name.upper()} LIBRARY")
        print("-" * (len(self._name) + 10))
        print("Show all books : 1")
        print("Borrow a book : 2")
        print("Return a book : 3")
        print("Exit : 4")
        choice = int(input())
        if choice == 1:
            self.show_books()
            self.menu(member)
        elif choice == 2:
            pass  # TODO
        elif choice == 3:
            pass  # TODO
        elif choice == 4:
            print("Goodbye")

library = Library("BIS")
library.add_book(Book("Born a Crime", "Trevor Noah", 2016))
library.add_book(Book("Harry Potter 1", "J. K. Rowling", 1997))
library.add_book(Book("The Hobbit", "J.R.R. Tolkien", 1937))

max_member = Member("Max")
library.menu(max_member)
