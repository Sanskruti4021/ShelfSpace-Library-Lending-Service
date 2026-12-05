
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from store import BookRepository, LoanRepository
from seed import seed_data
from library_service import (
    LibraryService,
    NoCopyAvailableError,
    LoanNotFoundError
)

app = FastAPI(title="ShelfSpace Library API")

# Create repositories
book_repo = BookRepository()
loan_repo = LoanRepository()

# Load sample books
seed_data(book_repo)

# Create service
library_service = LibraryService(book_repo, loan_repo)

# Request model
class CheckoutRequest(BaseModel):
    isbn: str
    borrower_name: str


# GET all books
@app.get("/books")
def get_books():
    return book_repo.list()


# POST checkout
@app.post("/checkout")
def checkout(request: CheckoutRequest):

    try:
        loan = library_service.checkout(
            request.isbn,
            request.borrower_name
        )

        return {
            "message": "Book checked out successfully",
            "loan_id": loan.loan_id,
            "borrower_name": loan.borrower_name,
            "due_date": loan.due_date
        }

    except NoCopyAvailableError as error:
        raise HTTPException(
            status_code=409,
            detail=str(error)
        )


# POST return
@app.post("/return/{loan_id}")
def return_book(loan_id: str):

    try:
        loan = library_service.return_copy(loan_id)

        return {
            "message": "Book returned successfully",
            "loan_id": loan.loan_id
        }

    except LoanNotFoundError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )


# GET loan by ID
@app.get("/loans/{loan_id}")
def get_loan(loan_id: str):

    loan = loan_repo.get(loan_id)

    if loan is None:
        raise HTTPException(
            status_code=404,
            detail="Loan not found"
        )

    return {
        "loan_id": loan.loan_id,
        "borrower_name": loan.borrower_name,
        "isbn": loan.copy.book.isbn,
        "due_date": loan.due_date,
        "returned": loan.returned
    }


# GET ranked book search
@app.get("/books/search")
def search_books(q: str):

    results = library_service.search_books(q)

    return [
        {
            "title": item["book"].title,
            "author": item["book"].author,
            "isbn": item["book"].isbn,
            "score": item["score"]
        }
        for item in results
    ]
