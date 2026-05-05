class Library:
    def __init__(self):
        self.books = []
    def add_book(self, title):
        self.books.append(title)
        return f"Book '{title}' added to the library"
    def show_books(self):
        return f"Available Books: {','.join(self.books)}"
library = Library()
print(library.add_book("Python Programming"))
print(library.show_books())