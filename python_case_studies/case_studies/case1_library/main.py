# Q1. Create a Book class with a constructor (book_id, title, author). (4)
# Q2. Create objects and display book details. (4)
# Q3. Make available_copies private and implement a getter/setter. (4)
# Q4. Implement issue_book() and return_book(), updating the copies. (4)
# Q5. Create a Library class that stores multiple books and can search by title. (4)
# Q6. Handle issuing a book when the copies are 0, using exception handling. (4)
# Q7. Use datetime to store the issue date and calculate the due date (issue date + 14 days). (4)
# Q8. Create a fine.py module with a calculate_fine(days_late) function and import it. (4)
# Q9. Create a custom exception BookNotAvailableError and use it in Q6. (4)
# Q10. Use two threads to issue books for two members at the same time, with sleep() and join(). (4)
# Case Study 1 - Library Management System

import datetime
import threading
import time
import fine                                    # Q8 - importing custom module


# Q9 - custom exception
class BookNotAvailableError(Exception):
    pass


# Q1 - Book class with constructor
class Book:
    def __init__(self, book_id, title, author, copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.__available_copies = copies       # Q3 - private attribute

    # Q3 - getter
    def get_copies(self):
        return self.__available_copies

    # Q3 - setter with validation
    def set_copies(self, copies):
        if copies < 0:
            
            
            raise ValueError("Copies cannot be negative")
        self.__available_copies = copies

    # Q4 - business logic
    def issue_book(self):
        if self.__available_copies == 0:
            raise BookNotAvailableError(f"'{self.title}' is not available")   # Q6/Q9
        self.__available_copies -= 1
        issue_date = datetime.date.today()                  # Q7
        due_date = issue_date + datetime.timedelta(days=14) # Q7
        return issue_date, due_date

    def return_book(self, due_date, return_date):
        self.__available_copies += 1
        days_late = (return_date - due_date).days
        return fine.calculate_fine(days_late)              # Q8

    # Q2 - display
    def display(self):
        print(f"{self.book_id} | {self.title} | {self.author} | Copies: {self.__available_copies}")


# Q5 - container class
class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def search_by_title(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def display_all(self):
        print(f"\n--- {self.name} ---")
        for book in self.books:
            book.display()


# Q10 - threading

lock = threading.Lock()


def issue_for_member(member, book):
    print(f"{member} is requesting '{book.title}'...")
    time.sleep(1)
    with lock:                                 # avoid two threads changing copies together
        try:
            issue_date, due_date = book.issue_book()
            print(f"{member}: issued on {issue_date}, due on {due_date}")
        except BookNotAvailableError as e:     # Q6
            print(f"{member}: Error - {e}")


# ---------------- Main ----------------
b1 = Book(1, "Python Basics", "Guido", 1)
b2 = Book(2, "Data Science", "Wes McKinney", 3)

lib = Library("City Library")
lib.add_book(b1)
lib.add_book(b2)
lib.display_all()

# Q6 - exception handling demo
try:
    b1.set_copies(-2)
except ValueError as e:
    print("\nError:", e)

found = lib.search_by_title("python basics")
print("\nSearch result:", found.title if found else "Not found")

# Q10 - two members try to issue the same book (only 1 copy)
t1 = threading.Thread(target=issue_for_member, args=("Amit", b1))
t2 = threading.Thread(target=issue_for_member, args=("Neha", b1))
t1.start()
t2.start()
t1.join()
t2.join()

# Q8 - return late and calculate fine
due = datetime.date.today() - datetime.timedelta(days=3)
amount = b1.return_book(due, datetime.date.today())
print(f"\nBook returned 3 days late. Fine: Rs. {amount}")

lib.display_all()
