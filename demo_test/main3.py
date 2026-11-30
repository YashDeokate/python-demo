# - Q1 (4): Create a Book class with a constructor storing book ID, title, and author.
# - Q2 (4): Create a book object and add a method to display its details.
# Moderate — 20 marks
# - Q3 (4): Make the book’s available-copy count private. Add getter and setter methods.
# - Q4 (4): Implement a method to borrow a book. Reduce the available copies when a book is borrowed.
# - Q5 (4): Create a Library class that stores multiple books and can display them.
# - Q6 (4): Handle errors such as borrowing when no copies are available or setting a negative copy count.
# - Q7 (4): Use datetime to store the date a book is borrowed.
# Difficult — 12 marks
# - Q8 (4): Create a separate fine.py module containing a function to calculate a late-return fine. Import and use it.
# - Q9 (4): Create a ReferenceBook subclass of Book and override the borrow method so reference books cannot be borrowed.
# - Q10 (4): Generate a library report in a separate thread. Use sleep() and join().
import datetime

class book:
    def __init__(self,id,title,author):
        self.id=id
        self.name=title
        self.author=author
        self.count=0
        self.date=datetime.date.today()
        
    def set_count(self):
        try:
            
            
        