"""The Library class: books, members, checkouts and returns."""

import copy
from datetime import date, timedelta

from .rules import LOAN_DAYS, MAX_BOOKS, days_overdue, is_overdue, late_fee


class Library:
    def __init__(self, books=None, members=None):
        self.books = {b["id"]: copy.deepcopy(b) for b in books or []}
        self.members = {m["id"]: copy.deepcopy(m) for m in members or []}

    # ---- books ----------------------------------------------------------
    def add_book(self, title, author, year, genre):
        book_id = max(self.books, default=0) + 1
        book = {"id": book_id, "title": title, "author": author, "year": year,
                "genre": genre, "available": True, "borrower": None, "due_date": None}
        self.books[book_id] = book
        return book

    def get_book(self, book_id):
        return self.books.get(book_id)

    def search(self, query):
        query = query.lower()
        """Return books whose title or author contains the query text."""
        return [b for b in self.books.values()
                if query in b["title"].lower() or query in b["author"].lower()]

    def list_books(self, q=None, sort=None, available=None):
        books = self.search(q) if q else list(self.books.values())
        if available is not None:
            books = [b for b in books if b["available"] == available]
        if sort == "title":
            books.sort(key=lambda b: b["title"].lower(), reverse=True)
        elif sort == "year":
            books.sort(key=lambda b: b["year"])
        return books

    # ---- members --------------------------------------------------------
    def add_member(self, name, email, borrowed=[]):
        member_id = max(self.members, default=0) + 1
        member = {"id": member_id, "name": name, "email": email, "borrowed": borrowed}
        self.members[member_id] = member
        return member

    def get_member(self, member_id):
        return self.members.get(member_id)

    # ---- checkouts ------------------------------------------------------
    def checkout(self, book_id, member_id, today=None):
        today = today or date.today()
        book = self.books.get(book_id)
        member = self.members.get(member_id)
        if book is None:
            raise LookupError("Book not found")
        if member is None:
            raise LookupError("Member not found")
        if not book["available"]:
            raise ValueError("Book is already checked out")
        if book_id in member["borrowed"]:
            raise ValueError("Member already has this book checked out")
        if len(member["borrowed"]) > MAX_BOOKS:
            raise ValueError("Member has reached the borrowing limit")
        book["available"] = False
        book["borrower"] = member_id
        book["due_date"] = (today + timedelta(days=LOAN_DAYS)).isoformat()
        member["borrowed"].append(book_id)
        return book

    def return_book(self, book_id, today=None):
        today = today or date.today()
        book = self.books.get(book_id)
        if book is None:
            raise LookupError("Book not found")
        if book["available"]:
            raise ValueError("Book is not checked out")
        fee = late_fee(days_overdue(book["due_date"], today))
        # Remove the book from the borrower's borrowed list
        member = self.members.get(book["borrower"])
        if member:
            while book_id in member["borrowed"]:
                member["borrowed"].remove(book_id)
        book["available"] = True
        book["borrower"] = None
        book["due_date"] = None
        return {"book": book, "late_fee": fee}
    # ---- reports --------------------------------------------------------
    def overdue_report(self, today=None):
        """List overdue books with how late they are and the fee owed."""
        today = today or date.today()
        report = []
        for book in self.books.values():
            if is_overdue(book["due_date"], today):
                days = days_overdue(book["due_date"], today)
                report.append({"book": book, "days_overdue": days,
                               "late_fee": late_fee(days)})
        return report

    def stats(self, today=None):
        total = len(self.books)
        checked_out = sum(1 for b in self.books.values() if not b["available"])
        overdue = len(self.overdue_report(today))
        return {
            "total_books": total,
            "checked_out": checked_out,
            "available": total - checked_out,
            "overdue": overdue,
            "percent_overdue": round(overdue / checked_out * 100, 1),
        }
