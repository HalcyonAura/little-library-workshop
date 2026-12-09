"""Small builders shared by the tests."""

from datetime import date

TODAY = date(2026, 3, 10)


def make_book(book_id, title="A Book", author="An Author", year=2000, genre="Fiction"):
    return {"id": book_id, "title": title, "author": author, "year": year, "genre": genre,
            "available": True, "borrower": None, "due_date": None}


def make_member(member_id, name="Member"):
    return {"id": member_id, "name": name, "email": f"{name.lower()}@example.com",
            "borrowed": []}
