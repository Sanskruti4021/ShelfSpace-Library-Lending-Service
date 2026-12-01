<<<<<<< HEAD

# ShelfSpace - Library Lending Service

## Overview

ShelfSpace is a simple library lending service developed
using Python.

It manages books, physical copies, and borrowing records
using an in-memory storage system.

## Features

- Manage books and their physical copies.
- Store data using Python dictionaries.
- Checkout available books.
- Automatically calculate a 14-day due date.
- Return borrowed books.
- Handle unavailable copies and invalid loans.
- Unit testing using pytest.

## Project Structure

ShelfSpace/
- models.py
- store.py
- library_service.py
- test_library_service.py
- requirements.txt
- README.md

## Technologies Used

- Python
- Dataclasses
- Pytest
- In-memory storage (Dictionaries)

## Installation

Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL

Navigate to the project folder:

cd ShelfSpace

Install dependencies:

pip install -r requirements.txt

## Run Tests

pytest -v

## Architecture

The project follows a layered architecture:

1. Models Layer:
   Defines Book, Copy and Loan.

2. Repository Layer:
   Handles in-memory storage and retrieval.

3. Service Layer:
   Implements checkout and return business rules.

4. Testing Layer:
   Verifies application functionality using pytest.

## Learning Outcome

Learned domain modeling, separation of concerns,
repository patterns, service-layer business logic,
exception handling and unit testing.
=======
# ShelfSpace-Library-Lending-Service
A Python-based library lending system demonstrating clean architecture, in-memory storage, business logic, and unit testing using pytest.
>>>>>>> a3156a5dda163dce1ec2a13d548d146dcd491289
