
import pytest
from datetime import date, timedelta

from models import Book, Copy
from store import BookRepository, LoanRepository

from library_service import (
    LibraryService,
    NoCopyAvailableError,
    LoanNotFoundError,
    LoanAlreadyReturnedError
)


# Setup function
@pytest.fixture
def library():

    book_repo = BookRepository()
    loan_repo = LoanRepository()

    service = LibraryService(book_repo, loan_repo)

    # Create a book
    book = Book(
        title="Python Programming",
        author="John Smith",
        isbn="12345"
    )

    book_repo.add(book)

    # Add two physical copies
    copy1 = Copy("C1", book)
    copy2 = Copy("C2", book)

    book_repo.add_copy(copy1)
    book_repo.add_copy(copy2)

    return service, book_repo, loan_repo


# Test 1: Successful checkout
def test_successful_checkout(library):

    service, book_repo, loan_repo = library

    loan = service.checkout("12345", "Rahul")

    assert loan.borrower_name == "Rahul"
    assert loan.returned is False
    assert loan.due_date == date.today() + timedelta(days=14)
    assert loan.copy.is_available is False


# Test 2: No copies available
def test_checkout_no_copies_available(library):

    service, book_repo, loan_repo = library

    service.checkout("12345", "Rahul")
    service.checkout("12345", "Amit")

    with pytest.raises(NoCopyAvailableError):
        service.checkout("12345", "Priya")


# Test 3: Successful return
def test_successful_return(library):

    service, book_repo, loan_repo = library

    loan = service.checkout("12345", "Rahul")

    returned_loan = service.return_copy(loan.loan_id)

    assert returned_loan.returned is True
    assert returned_loan.copy.is_available is True


# Test 4: Returning an already returned loan
def test_return_already_returned_loan(library):

    service, book_repo, loan_repo = library

    loan = service.checkout("12345", "Rahul")

    service.return_copy(loan.loan_id)

    with pytest.raises(LoanAlreadyReturnedError):
        service.return_copy(loan.loan_id)


# Test 5: Invalid loan ID
def test_invalid_loan_id(library):

    service, book_repo, loan_repo = library

    with pytest.raises(LoanNotFoundError):
        service.return_copy("INVALID_ID")


# Test 6: Invalid ISBN
def test_invalid_isbn(library):

    service, book_repo, loan_repo = library

    with pytest.raises(NoCopyAvailableError):
        service.checkout("99999", "Rahul")
