class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(book, "added successfully")

    def display_books(self):
        print("Available Books:", self.books)

    def issue_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print(book, "issued successfully")
        else:
            print("Book not available")

# Creating object
lib = Library()

# Performing operations
lib.add_book("Python")
lib.add_book("Java")
lib.add_book("C Programming")

lib.display_books()

lib.issue_book("Python")

lib.display_books()