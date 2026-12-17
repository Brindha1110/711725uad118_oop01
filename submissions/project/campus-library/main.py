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


fluent = Book("Fluent Python", "Luciano Ramalho", 2)

print(fluent.describe())
fluent.borrow()
print(fluent.describe())