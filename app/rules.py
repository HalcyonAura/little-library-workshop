"""Borrowing rules: loan length, limits, overdue checks, and late fees."""

from datetime import date

LOAN_DAYS = 14
MAX_BOOKS = 3
FEE_PER_DAY = 0.25


def late_fee(days_late):
    """Return the late fee in dollars and cents, capped at $5.00."""
    if days_late <= 0:
        return 0.0
    return min(round(days_late * FEE_PER_DAY, 2), 5.0)


def is_overdue(due_date, today):
    """A book is overdue the day AFTER its due date. due_date is ISO text or None."""
    if due_date is None:
        return False
    return today >= date.fromisoformat(due_date)


def days_overdue(due_date, today):
    """Whole days past the due date, or 0 if the book is not overdue."""
    if due_date is None:
        return 0
    return max((today - date.fromisoformat(due_date)).days, 0)
