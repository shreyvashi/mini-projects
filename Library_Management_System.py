
class Book:

    def __init__(self, title, author, book_id, is_available=True):
        self.title = title
        self.author = author
        self.book_id = book_id
        self.is_available = is_available

    def display_info(self):
        print(f"Book title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Book ID: {self.book_id}")

        if self.is_available:
            print("Availability: Available")
        else:
            print("Availability: Borrowed")


class Member:

    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []

    def display_member(self):
        print(f"Name: {self.name}")
        print(f"Member ID: {self.member_id}")

        print("Borrowed Books:")
        if not self.borrowed_books:
            print("No books borrowed.")
        else:
            for book in self.borrowed_books:
                print(f"{book.title} (ID: {book.book_id})")


class Library:

    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully!")

    def register_member(self, member):
        self.members.append(member)
        print("Member registered successfully!")

    def display_books(self):

        if not self.books:
            print("No books available.")

        else:
            for book in self.books:
                book.display_info()
                print("--------------------")

    def display_members(self):

        if not self.members:
            print("No members registered.")

        else:
            for member in self.members:
                member.display_member()
                print("--------------------")

    def borrow_book(self, book_id, member_id):

        book_found = False

        for book in self.books:
            if book.book_id == book_id:
                book_found = True

                if book.is_available:
                    member_found = False

                    for member in self.members:
                        if member.member_id == member_id:
                            member_found = True

                            book.is_available = False
                            member.borrowed_books.append(book)

                            print("Book borrowed successfully!")
                            break

                    if not member_found:
                        print("Member not found. Please register first.")

                else:
                    print("Sorry! This book is already borrowed.")

                break

        if not book_found:
            print("Book not found!")

    def return_book(self, book_id, member_id):

        book_found = False

        for book in self.books:
            if book.book_id == book_id:
                book_found = True

                if not book.is_available:
                    member_found = False

                    for member in self.members:
                        if member.member_id == member_id:
                            member_found = True

                            if book in member.borrowed_books:
                                book.is_available = True
                                member.borrowed_books.remove(book)

                                print("Book returned successfully!")

                            else:
                                print("This member hasn't borrowed this book.")

                            break

                    if not member_found:
                        print("Member not found!")

                else:
                    print("This book is not borrowed.")

                break

        if not book_found:
            print("Book not found!")


# Creating Library
library = Library()

# Creating Books
book1 = Book("Python Programming", "John Smith", 101)
book2 = Book("Machine Learning", "Andrew Ng", 102)
book3 = Book("Data Structures", "Mark Allen", 103)

# Creating Members
member1 = Member("Shrey", 1)
member2 = Member("Rahul", 2)

# Adding Books
library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

# Registering Members
library.register_member(member1)
library.register_member(member2)

# Testing Borrowing
library.borrow_book(101, 1)

# Testing Returning
library.return_book(101, 1)

# Displaying Books and Members
print("\n--- Library Books ---")
library.display_books()

print("\n--- Library Members ---")
library.display_members()
