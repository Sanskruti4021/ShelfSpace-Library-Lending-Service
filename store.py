
from models import Book, Copy, Loan


class BookRepository:

    def __init__(self):
        self.books = {}
        self.copies = {}

    # Add a book
    def add(self, book):
        self.books[book.isbn] = book
        return book

    # Get a book using ISBN
    def get(self, isbn):
        return self.books.get(isbn)

    # List all books
    def list(self):
        return list(self.books.values())

    # Add a physical copy
    def add_copy(self, copy):
        self.copies[copy.copy_id] = copy
        return copy

    # Get a physical copy
    def get_copy(self, copy_id):
        return self.copies.get(copy_id)

    # List copies belonging to a particular book
    def list_copies(self, isbn):
        return [
            copy for copy in self.copies.values()
            if copy.book.isbn == isbn
        ]


class LoanRepository:

    def __init__(self):
        self.loans = {}

    # Add a loan
    def add(self, loan):
        self.loans[loan.loan_id] = loan
        return loan

    # Get a loan using loan ID
    def get(self, loan_id):
        return self.loans.get(loan_id)

    # List all loans
    def list(self):
        return list(self.loans.values())
