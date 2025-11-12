# main.py
from src.library import Library
from src.book import Book
from src.borrower import Borrower


def main():
    library = Library()

    while True:
        print("Library Management System")
        print("1. Add Book")
        print("2. Update Book Quantity")
        print("3. Remove Book")
        print("4. Add Borrower")
        print("5. Update Borrower Contact")
        print("6. Remove Borrower")
        print("7. Borrow Book")
        print("8. Return Book")
        print("9. Search Books")
        print("10. Show Overdue Books")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            title = input("Title: ")
            author = input("Author: ")
            isbn = input("ISBN: ")
            genre = input("Genre: ")
            quantity = int(input("Quantity: "))
            book = Book(title, author, isbn, genre, quantity)
            library.add_book(book)

        elif choice == "2":
            isbn = input("ISBN: ")
            new_quantity = int(input("New Quantity: "))
            library.update_book(isbn, new_quantity)

        elif choice == "3":
            isbn = input("ISBN: ")
            library.remove_book(isbn)

        elif choice == "4":
            name = input("Name: ")
            contact = input("Contact: ")
            mid = input("Membership ID: ")
            borrower = Borrower(name, contact, mid)
            library.add_borrower(borrower)

        elif choice == "5":
            mid = input("Membership ID: ")
            new_contact = input("New Contact: ")
            library.update_borrower(mid, new_contact)

        elif choice == "6":
            mid = input("Membership ID: ")
            library.remove_borrower(mid)

        elif choice == "7":
            mid = input("Membership ID: ")
            isbn = input("Book ISBN: ")
            library.borrow_book(mid, isbn)

        elif choice == "8":
            mid = input("Membership ID: ")
            isbn = input("Book ISBN: ")
            library.return_book(mid, isbn)

        elif choice == "9":
            keyword = input("Enter book title or author: ")
            library.search_books(keyword)

        elif choice == "10":
            library.show_overdue_books()

        elif choice == "0":
            print("Exiting... Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
