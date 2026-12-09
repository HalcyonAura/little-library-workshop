import pytest
from helpers import make_book, make_member

from app import create_app
from app.library import Library


@pytest.fixture
def lib():
    """A small library: five available books and two members."""
    return Library(
        books=[
            make_book(1, "Dracula", "Bram Stoker", 1897, "Horror"),
            make_book(2, "Emma", "Jane Austen", 1815, "Romance"),
            make_book(3, "Moby-Dick", "Herman Melville", 1851, "Adventure"),
            make_book(4, "Frankenstein", "Mary Shelley", 1818, "Horror"),
            make_book(5, "Treasure Island", "Robert Louis Stevenson", 1883, "Adventure"),
        ],
        members=[make_member(1, "Alice"), make_member(2, "Ben")],
    )


@pytest.fixture
def client():
    """A test client for the app, loaded with the starter data."""
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()
