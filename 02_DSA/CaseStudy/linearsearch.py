#library Book Management System

class Library:
    def __init__(self):
        self.books = []
    def accept(self):
        n = int(input("Enter number of books: "))
        for i in range(n):
            book_id = int(input("Enter Book ID: "))
            self.books.append(book_id)
    def linear_search(self):
        key = int(input("Enter Book ID to search: "))
        for i in range(len(self.books)):
            if self.books[i] == key:
                print("Book Found")
                return
        print("Book Not Found")
l = Library()
l.accept()
l.linear_search()