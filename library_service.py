
from datetime import date, timedelta
from uuid import uuid4
from typing import Protocol

from models import Loan


# Repository interfaces

class BookRepositoryInterface(Protocol):

    def get(self, isbn):
        ...

    def list(self):
        ...

    def list_copies(self, isbn):
        ...

class LoanRepositoryInterface(Protocol):

    def add(self, loan):
        ...

    def get(self, loan_id):
        ...


# Custom exceptions

class NoCopyAvailableError(Exception):
    pass


class LoanNotFoundError(Exception):
    pass


class LoanAlreadyReturnedError(Exception):
    pass


# Library service

class LibraryService:

    def __init__(self, book_repository, loan_repository):
        self.book_repository = book_repository
        self.loan_repository = loan_repository

    # Checkout a book
    def checkout(self, isbn, borrower_name):

        book = self.book_repository.get(isbn)

        if book is None:
            raise NoCopyAvailableError(
                f"No book found with ISBN: {isbn}"
            )

        copies = self.book_repository.list_copies(isbn)

        # Find an available copy
        available_copy = next(
            (copy for copy in copies if copy.is_available),
            None
        )

        if available_copy is None:
            raise NoCopyAvailableError(
                f"No available copies for ISBN: {isbn}"
            )

        # Mark copy as unavailable
        available_copy.is_available = False

        # Create loan
        loan = Loan(
            loan_id=str(uuid4()),
            copy=available_copy,
            borrower_name=borrower_name,
            due_date=date.today() + timedelta(days=14)
        )

        self.loan_repository.add(loan)

        return loan

    # Return a borrowed book
    def return_copy(self, loan_id):

        loan = self.loan_repository.get(loan_id)

        if loan is None:
            raise LoanNotFoundError(
                f"Loan not found: {loan_id}"
            )

        if loan.returned:
            raise LoanAlreadyReturnedError(
                f"Loan {loan_id} has already been returned"
            )

        # Update loan and copy status
        loan.returned = True
        loan.copy.is_available = True

        return loan


    def search_books(self, query):

        query = query.strip().lower()

        if not query:
            return []

        results = []

        for book in self.book_repository.list():

            title = book.title.lower()
            author = book.author.lower()

            score = 0

            if title == query:
                score += 10
            elif query in title:
                score += 5

            if query in author:
                score += 3

            if score > 0:
                results.append({
                    "book": book,
                    "score": score
                })

        results = sorted(
            results,
            key=lambda item: item["score"],
            reverse=True
        )

        return results[:10]

