class Book:
    def __init__(self, title, author, available):
        self.title = title
        self.author = author
        self.available = available

    def __str__(self):
        return f"Title: {self.title} | Author: {self.author} | Available: {self.available}"


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def display_books(self):
        if self.available_books():
            for book in self.books:
                if book.available:
                    print(book)
        else:
            print("No available books")

    def search_book(self, title):
        for book in self.books:
            if book.title == title and book.available:
                return True
        return False

    def borrow(self, title):
        for book in self.books:
            if book.title == title and book.available:
                book.available = False
                return True
        return False

    def return_book(self,title):
        for book in self.books:
            if book.title == title and not book.available:
                book.available = True
                return "Book succesfully returned"
        return "Book already available or not in catalogue"
        

    def available_books(self):
        counter = 0
        for book in self.books:
            if book.available:
                counter += 1
        if counter > 0:
            return True
        return False





books = [
    ("Harry Potter", "J.K. Rowling", True),
    ("The Hobbit", "J.R.R. Tolkien", True),
    ("1984", "George Orwell", False),
    ("Animal Farm", "George Orwell", True),
    ("The Great Gatsby", "F. Scott Fitzgerald", False),
    ("To Kill a Mockingbird", "Harper Lee", True),
    ("Lord of the Flies", "William Golding", True),
    ("The Hunger Games", "Suzanne Collins", False),
    ("The Catcher in the Rye", "J.D. Salinger", True),
    ("Of Mice and Men", "John Steinbeck", False)
]

library = Library()
for title, author, available in books:
    book = Book(title, author, available)
    library.add_book(book)


while True:

    menu = int(input("""===== LIBRARY SYSTEM =====

1. Display available books
2. Add a book
3. Search for a book
4. Borrow a book
5. Return a book
6. Exit
""")
)
    if menu == 1:
        library.display_books()

    elif menu == 2:
        title = input("Title: ")
        author = input("Author: ")
        available = input("Available: ").lower()

        if available == "true":
            available = True
        else:
            available = False
        book = Book(title, author, available)
        library.add_book(book)

    elif menu == 3:
        title = input("Title: ")
        available = library.search_book(title)
        if available:
            print(f"{title} is available")
        else:
            print(f"{title} is not available or not in the library catalogue.")

    elif menu == 4:
        title = input("Title: ")
        available = library.search_book(title)
        if available:
            library.borrow(title)
            print("You have successfully borrowed the book")
        else:
            print("Title is out on loan or not in our catalogue")
        
    elif menu == 5:
        title = input("Title: ")
        result = library.return_book(title)
        print(result)

    elif menu == 6:
        print("Thanks for using the library.")
        break

    else:
        print("Invalid input.")



