# Name: Ritik Kumar Singh
# Roll Number: RU-25-11184
# Unit: 3
# Question Number: 3.3

from datetime import date, timedelta

class Book:
    def __init__(self, isbn, title, author):
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        cleaned = isbn.replace("-", "")
        return cleaned.isdigit() and len(cleaned) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed_books = []
        self.fine_balance = 0.0

class Library:
    default_loan_days = 14

    def __init__(self):
        self.catalog = []
        self.members = {}
        self.transactions = []

    @classmethod
    def set_default_loan_days(cls, days):
        if days > 0:
            cls.default_loan_days = days

    def add_book(self, book):
        if not Book.valid_isbn(book.isbn):
            print("Invalid ISBN. Book not added.")
            return
        self.catalog.append(book)

    def add_member(self, member):
        self.members[member.member_id] = member

    def search(self, query):
        return [b for b in self.catalog
                if query.lower() in b.title.lower() or query.lower() in b.author.lower()]

    def issue(self, member_id, isbn):
        member = self.members.get(member_id)
        book = next((b for b in self.catalog if b.isbn == isbn), None)
        if member is None or book is None:
            print("Member or book not found.")
            return
        if not book.available:
            print("Book is unavailable.")
            return
        if len(member.borrowed_books) >= 3:
            print("Borrowing limit reached (3 books).")
            return
        book.available = False
        due = date.today() + timedelta(days=self.default_loan_days)
        member.borrowed_books.append((book, due))
        self.transactions.append(f"{member.name} borrowed {book.title}; due {due}")
        print("Book issued. Due date:", due)

    def return_book(self, member_id, isbn):
        member = self.members.get(member_id)
        if member is None:
            print("Member not found.")
            return
        record = next((r for r in member.borrowed_books if r[0].isbn == isbn), None)
        if record is None:
            print("This member has not borrowed that book.")
            return
        book, due = record
        late_days = max(0, (date.today() - due).days)
        fine = late_days * 5
        member.fine_balance += fine
        member.borrowed_books.remove(record)
        book.available = True
        self.transactions.append(f"{member.name} returned {book.title}; fine Rs. {fine}")
        print(f"Book returned. Late fine: Rs. {fine}")

library = Library()
library.add_book(Book("1234567890", "Python Basics", "A. Sharma"))
library.add_book(Book("9780135166307", "Learning Python", "Mark Lutz"))
library.add_book(Book("9781492051367", "Python Crash Course", "Eric Matthes"))
library.add_member(Member("M01", "Aman"))
library.add_member(Member("M02", "Neha"))

while True:
    print("\n1. Add book  2. Add member  3. Search book")
    print("4. Issue book  5. Return book  6. Set loan days")
    print("7. Show transactions  0. Exit")
    choice = input("Choose: ").strip()

    if choice == "0":
        break
    elif choice == "1":
        isbn = input("ISBN (10 or 13 digits): ")
        title = input("Title: ")
        author = input("Author: ")
        library.add_book(Book(isbn, title, author))
    elif choice == "2":
        member_id = input("Member ID: ")
        name = input("Member name: ")
        library.add_member(Member(member_id, name))
        print("Member added.")
    elif choice == "3":
        query = input("Enter title or author: ")
        matches = library.search(query)
        for book in matches:
            print(book.isbn, "|", book.title, "|", book.author,
                  "|", "Available" if book.available else "Issued")
        if not matches:
            print("No matching book.")
    elif choice == "4":
        library.issue(input("Member ID: "), input("Book ISBN: "))
    elif choice == "5":
        library.return_book(input("Member ID: "), input("Book ISBN: "))
    elif choice == "6":
        days = int(input("New default loan days: "))
        Library.set_default_loan_days(days)
        print("Default loan period updated.")
    elif choice == "7":
        for transaction in library.transactions:
            print(transaction)
        if not library.transactions:
            print("No transactions yet.")
    else:
        print("Invalid choice.")
