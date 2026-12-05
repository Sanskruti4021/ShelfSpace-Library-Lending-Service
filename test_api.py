
import pytest
from fastapi.testclient import TestClient

from main import app, book_repo, loan_repo
from seed import seed_data


client = TestClient(app)


# Reset data before every test
@pytest.fixture(autouse=True)
def setup_data():

    book_repo.books.clear()
    book_repo.copies.clear()
    loan_repo.loans.clear()

    seed_data(book_repo)


# Test 1: Successful checkout
def test_checkout_success():

    response = client.post(
        "/checkout",
        json={
            "isbn": "ISBN001",
            "borrower_name": "Rahul"
        }
    )

    assert response.status_code == 200
    assert response.json()["borrower_name"] == "Rahul"


# Test 2: Checkout when no copies are available
def test_checkout_no_copies():

    client.post(
        "/checkout",
        json={"isbn": "ISBN001", "borrower_name": "Rahul"}
    )

    client.post(
        "/checkout",
        json={"isbn": "ISBN001", "borrower_name": "Amit"}
    )

    response = client.post(
        "/checkout",
        json={"isbn": "ISBN001", "borrower_name": "Priya"}
    )

    assert response.status_code == 409


# Test 3: Get unknown loan
def test_unknown_loan():

    response = client.get("/loans/INVALID123")

    assert response.status_code == 404
    assert response.json()["detail"] == "Loan not found"


# Test 4: Search books with correct ranking
def test_search_ranking():

    response = client.get(
        "/books/search",
        params={"q": "Data Science"}
    )

    assert response.status_code == 200

    results = response.json()

    assert len(results) >= 2
    assert results[0]["title"] == "Data Science"
    assert results[0]["score"] == 10

    assert results[1]["title"] == "Python Data Science"
    assert results[1]["score"] == 5


# Test 5: Successful book return
def test_return_success():

    checkout = client.post(
        "/checkout",
        json={
            "isbn": "ISBN001",
            "borrower_name": "Rahul"
        }
    )

    loan_id = checkout.json()["loan_id"]

    response = client.post(f"/return/{loan_id}")

    assert response.status_code == 200
    assert response.json()["message"] == "Book returned successfully"
