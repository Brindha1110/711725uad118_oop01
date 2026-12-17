class Box:
    def __init__(self, size):
        self.size = size

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        if value <= 0:
            raise ValueError("size must be positive")
        self._size = value


class Book:
    def __init__(self, title, author, edition):
        self.title = title
        self.author = author
        self.edition = edition
        self.available = True

    def describe(self):
        return f"{self.title} by {self.author}, Edition {self.edition}, Available: {self.available}"

    def borrow(self):
        self.available = False

    @classmethod
    def from_line(cls, text):
        title, author, edition = text.split(";")
        return cls(title, author, int(edition))


class Member:
    def __init__(self, name, max_books):
        self.name = name
        self.max_books = max_books


# Box
print(Box(3).size)

# Book
fluent = Book("Fluent Python", "Luciano Ramalho", 2)
print(fluent.describe())
fluent.borrow()
print(fluent.describe())

# Member
asha = Member("Asha", 2)
print(asha.name, "can borrow", asha.max_books, "books")

# Create Book from string
boring = Book.from_line("Automate the Boring Stuff;Al Sweigart;1")
print(boring.describe())