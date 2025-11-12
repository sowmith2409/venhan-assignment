from datetime import datetime, timedelta
from src.book import Book
from src.borrower import Borrower

class Library:
    def __init__(self):
        self.books = []
        self.borrowers = []
        
    def add_book(self, book):
        for existing in self.books:
            if existing.isbn == book.isbn:
                print("Book with this ISBN already exists.")
                return
        self.books.append(book)
        print("Book added successfully!")
        
    def update_book(self, isbn, new_quantity):
        for book in self.books:
            if book.isbn == isbn:
                book.update_quantity(new_quantity)
                print("Book quantity updated successfully!")
                return
        print("Book not found.")
        
    def remove_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                if book.quantity > 0:
                    self.books.remove(book)
                    print("Book removed successfully!")
                    return
        print("Book not found or unavailable.")
        
    def add_borrower(self, borrower):
        for existing in self.borrowers:
            if existing.membership_id == borrower.membership_id:
                print("Borrower already exists.")
                return
        self.borrowers.append(borrower)
        print("Borrower added successfully!")

    def update_borrower(self, membership_id, new_contact):
        for borrower in self.borrowers:
            if borrower.membership_id == membership_id:
                borrower.update_contact(new_contact)
                print("Borrower contact updated!")
                return
        print("Borrower not found.")

    def remove_borrower(self, membership_id):
        for borrower in self.borrowers:
            if borrower.membership_id == membership_id:
                if len(borrower.borrowed_books) == 0:
                    self.borrowers.remove(borrower)
                    print("✅ Borrower removed successfully!")
                    return
                else:
                    print("Borrower has borrowed books; cannot remove.")
                    return
        print("Borrower not found.")
    
    def borrow_book(self, membership_id, isbn):
        borrower = next((b for b in self.borrowers if b.membership_id == membership_id), None)
        book = next((b for b in self.books if b.isbn == isbn), None)

        if not borrower:
            print("Borrower not found.")
            return
        if not book:
            print("Book not found.")
            return
        if book.quantity <= 0:
            print("Book is currently unavailable.")
            return

        book.quantity -= 1
        due_date = datetime.now() + timedelta(days=14)
        borrower.borrowed_books.append((book, due_date))
        print(f" Book borrowed successfully! Due date: {due_date.strftime('%Y-%m-%d')}")

    def return_book(self, membership_id, isbn):
        borrower = next((b for b in self.borrowers if b.membership_id == membership_id), None)
        if not borrower:
            print("Borrower not found.")
            return

        for i, (book, due_date) in enumerate(borrower.borrowed_books):
            if book.isbn == isbn:
                borrower.borrowed_books.pop(i)
                book.quantity += 1
                print("Book returned successfully!")
                return
        print("Book not found in borrowed list.")


    def search_books(self, keyword):
        results = [book for book in self.books if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower()]
        if results:
            print("Search Results:")
            for b in results:
                print(f"  - {b.title} by {b.author} ({b.quantity} available)")
        else:
            print("No books found.")

    def show_overdue_books(self):
        print("Overdue Books:")
        today = datetime.now()
        for borrower in self.borrowers:
            for book, due_date in borrower.borrowed_books:
                if today > due_date:
                    print(f"{book.title} (Borrower: {borrower.name}) - Due on {due_date.strftime('%Y-%m-%d')}")