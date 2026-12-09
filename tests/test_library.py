from datetime import timedelta

import pytest
from helpers import TODAY

from app.pagination import paginate
from app.rules import is_overdue, late_fee


# ---- checkout and return ---------------------------------------------------

def test_checkout_marks_book_unavailable(lib):
    book = lib.checkout(1, 1, today=TODAY)
    assert book["available"] is False
    assert book["borrower"] == 1


def test_checkout_sets_due_date_14_days_out(lib):
    book = lib.checkout(1, 1, today=TODAY)
    assert book["due_date"] == (TODAY + timedelta(days=14)).isoformat()


def test_checkout_unknown_book_raises(lib):
    with pytest.raises(LookupError):
        lib.checkout(99, 1)


def test_checkout_unknown_member_raises(lib):
    with pytest.raises(LookupError):
        lib.checkout(1, 99)


def test_return_makes_book_available(lib):
    lib.checkout(1, 1, today=TODAY)
    result = lib.return_book(1, today=TODAY)
    assert result["book"]["available"] is True
    assert result["book"]["borrower"] is None


def test_return_on_time_has_no_fee(lib):
    lib.checkout(1, 1, today=TODAY)
    due = TODAY + timedelta(days=14)
    assert lib.return_book(1, today=due)["late_fee"] == 0


def test_return_late_has_a_fee(lib):
    lib.checkout(1, 1, today=TODAY)
    late = TODAY + timedelta(days=17)
    assert lib.return_book(1, today=late)["late_fee"] > 0


def test_return_book_that_is_not_checked_out_raises(lib):
    with pytest.raises(ValueError):
        lib.return_book(1)


# ---- search, sort, add -----------------------------------------------------

def test_search_matches_title(lib):
    assert [b["title"] for b in lib.search("Dracula")] == ["Dracula"]


def test_search_matches_author(lib):
    assert [b["title"] for b in lib.search("Austen")] == ["Emma"]


def test_sort_by_year_oldest_first(lib):
    years = [b["year"] for b in lib.list_books(sort="year")]
    assert years == sorted(years)


def test_add_book_gets_next_id(lib):
    book = lib.add_book("Persuasion", "Jane Austen", 1817, "Romance")
    assert book["id"] == 6
    assert book["available"] is True


# ---- overdue report --------------------------------------------------------

def test_overdue_report_lists_late_books(lib):
    lib.checkout(1, 1, today=TODAY)
    report = lib.overdue_report(today=TODAY + timedelta(days=20))
    assert [row["book"]["id"] for row in report] == [1]
    assert report[0]["days_overdue"] == 6


def test_overdue_report_skips_books_not_yet_due(lib):
    lib.checkout(1, 1, today=TODAY)
    assert lib.overdue_report(today=TODAY + timedelta(days=5)) == []


def test_pagination_counts_all_items():
    assert paginate(list(range(12)), page=1, per_page=5)["total"] == 12


# ---- known problems (xfail) ------------------------------------------------
# Each test below describes correct behavior that the code does not have yet.

@pytest.mark.xfail(reason="Known bug: search should ignore upper/lower case")
def test_search_ignores_case(lib):
    assert [b["title"] for b in lib.search("dracula")] == ["Dracula"]


@pytest.mark.xfail(reason="Known bug: a book due today is not overdue yet")
def test_book_due_today_is_not_overdue():
    assert not is_overdue(TODAY.isoformat(), TODAY)
    assert is_overdue(TODAY.isoformat(), TODAY + timedelta(days=1))


@pytest.mark.xfail(reason="Known bug: a checked-out book cannot be checked out again")
def test_cannot_check_out_a_book_that_is_already_out(lib):
    lib.checkout(1, 1, today=TODAY)
    with pytest.raises(ValueError):
        lib.checkout(1, 2, today=TODAY)


@pytest.mark.xfail(reason="Known bug: the borrowing limit is 3 books")
def test_member_cannot_borrow_more_than_three_books(lib):
    for book_id in (1, 2, 3):
        lib.checkout(book_id, 1, today=TODAY)
    with pytest.raises(ValueError):
        lib.checkout(4, 1, today=TODAY)


@pytest.mark.xfail(reason="Known bug: 12 books at 5 per page is 3 pages")
def test_total_pages_rounds_up():
    assert paginate(list(range(12)), page=1, per_page=5)["total_pages"] == 3


@pytest.mark.xfail(reason="Known bug: new members should start with no books")
def test_new_members_do_not_share_a_borrowed_list(lib):
    first = lib.add_member("Cara", "cara@example.com")
    second = lib.add_member("Dev", "dev@example.com")
    lib.checkout(1, first["id"], today=TODAY)
    assert second["borrowed"] == []


@pytest.mark.xfail(reason="Known bug: stats should work when nothing is checked out")
def test_stats_with_nothing_checked_out(lib):
    assert lib.stats(today=TODAY)["percent_overdue"] == 0


@pytest.mark.xfail(reason="Known bug: late fees are capped per the README")
def test_late_fee_has_a_cap():
    assert late_fee(100) <= 5.00


@pytest.mark.xfail(reason="Known bug: sort by title should be A to Z")
def test_sort_by_title_is_alphabetical(lib):
    titles = [b["title"] for b in lib.list_books(sort="title")]
    assert titles == sorted(titles, key=str.lower)
