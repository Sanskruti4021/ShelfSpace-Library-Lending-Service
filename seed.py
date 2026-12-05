
from models import Book, Copy


def seed_data(book_repo):

    books = [
        ("Python Programming", "John Smith", "ISBN001"),
        ("Advanced Python", "Robert Brown", "ISBN002"),
        ("Python for Beginners", "Alice Johnson", "ISBN003"),
        ("Data Science", "David Miller", "ISBN004"),
        ("Data Analytics", "Sarah Wilson", "ISBN005"),
        ("Machine Learning", "Andrew Ng", "ISBN006"),
        ("Deep Learning", "Ian Goodfellow", "ISBN007"),
        ("Web Development", "Jon Duckett", "ISBN008"),
        ("Full Stack Development", "John Smith", "ISBN009"),
        ("Java Programming", "James Gosling", "ISBN010"),
        ("C++ Programming", "Bjarne Stroustrup", "ISBN011"),
        ("Database Management", "Abraham Silberschatz", "ISBN012"),
        ("Data Structures", "Mark Allen", "ISBN013"),
        ("Algorithms", "Thomas Cormen", "ISBN014"),
        ("Artificial Intelligence", "Stuart Russell", "ISBN015"),
        ("Computer Networks", "Andrew Tanenbaum", "ISBN016"),
        ("Operating Systems", "Abraham Silberschatz", "ISBN017"),
        ("Python Data Science", "Jake VanderPlas", "ISBN018"),
        ("Learning Python", "Mark Lutz", "ISBN019"),
        ("Programming Fundamentals", "John Smith", "ISBN020")
    ]

    for title, author, isbn in books:

        book = Book(
            title=title,
            author=author,
            isbn=isbn
        )

        book_repo.add(book)

        # Add two physical copies of each book
        copy1 = Copy(f"{isbn}-C1", book)
        copy2 = Copy(f"{isbn}-C2", book)

        book_repo.add_copy(copy1)
        book_repo.add_copy(copy2)

    print("Successfully added 20 books and 40 copies!")
