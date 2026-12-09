"""HTML pages."""

from flask import (Blueprint, current_app, flash, redirect, render_template,
                   request, url_for)

web = Blueprint("web", __name__)


def library():
    return current_app.library


@web.get("/")
def index():
    q = request.args.get("q", "")
    books = library().list_books(q=q, sort=request.args.get("sort"))
    return render_template("index.html", books=books, q=q, total=len(books))


@web.get("/books/<int:book_id>")
def book_page(book_id):
    book = library().get_book(book_id)
    if book is None:
        return render_template("404.html"), 404
    borrower = library().get_member(book["borrower"]) if book["borrower"] else None
    return render_template("book.html", book=book, borrower=borrower,
                           members=library().members.values())


@web.post("/books/<int:book_id>/checkout")
def checkout(book_id):
    member_id = request.form.get("member_id", type=int)
    try:
        book = library().checkout(book_id, member_id)
        flash(f"Checked out. Due {book['due_date']}.")
    except (LookupError, ValueError) as problem:
        flash(str(problem))
    return redirect(url_for("web.book_page", book_id=book_id))


@web.post("/books/<int:book_id>/return")
def return_book(book_id):
    try:
        result = library().return_book(book_id)
        flash(f"Returned. Late fee: ${result['late_fee']:.2f}")
    except (LookupError, ValueError) as problem:
        flash(str(problem))
    return redirect(url_for("web.book_page", book_id=book_id))


@web.get("/overdue")
def overdue_page():
    return render_template("overdue.html", report=library().overdue_report())


@web.get("/members")
def members_page():
    return render_template("members.html", members=library().members.values(),
                           books=library().books)
