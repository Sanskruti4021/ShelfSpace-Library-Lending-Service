# ShelfSpace – Library Lending Service

ShelfSpace is a Python-based library lending service that manages books, copies, and loans. It uses an in-memory repository, a service layer, and a REST API built with FastAPI.

## Features

### Week 1 – Core Library Service
- Book, Copy, and Loan data models using Python dataclasses.
- In-memory repositories for managing books and loans.
- Checkout and return functionality.
- Custom exceptions for unavailable copies and invalid loans.
- Unit tests using pytest.

### Week 2 – Search, Ranking and REST API
- FastAPI-based REST API.
- Checkout and return endpoints.
- View all available books and loan details.
- Search books by title and author.
- Search ranking based on relevance:
  - Exact title match: +10 points
  - Title contains query: +5 points
  - Author contains query: +3 points
- Returns the top 10 search results.
- HTTP 409 for unavailable copies.
- HTTP 404 for unknown loans.
- 20 sample books with multiple copies each.
- API testing using FastAPI TestClient.

## Project Structure

```text
ShelfSpace/
├── models.py
├── store.py
├── library_service.py
├── main.py
├── seed.py
├── test_library_service.py
├── test_api.py
├── requirements.txt
└── README.md
```

## Installation and Setup

```bash
git clone https://github.com/Sanskruti4021/ShelfSpace-Library-Lending-Service.git
cd ShelfSpace-Library-Lending-Service

python -m venv venv
```

Activate the virtual environment:

Windows:
```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
uvicorn main:app --reload
```

Open the interactive API documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/books` | Get all books |
| POST | `/checkout` | Checkout a book |
| POST | `/return/{loan_id}` | Return a book |
| GET | `/loans/{loan_id}` | Get loan details |
| GET | `/books/search?q=Python` | Search and rank books |

## Run Tests

```bash
pytest -v
```

## Technologies Used

- Python
- FastAPI
- Pydantic
- Pytest
- Git and GitHub