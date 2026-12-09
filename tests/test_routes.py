import pytest


def test_list_books(client):
    data = client.get("/api/books").get_json()
    assert data["total"] == 12
    assert len(data["books"]) == 5


def test_get_book(client):
    data = client.get("/api/books/1").get_json()
    assert data["title"] == "Pride and Prejudice"


def test_checkout_book(client):
    response = client.post("/api/books/2/checkout", json={"member_id": 4})
    assert response.status_code == 200
    assert response.get_json()["available"] is False


def test_checkout_unknown_member_is_404(client):
    response = client.post("/api/books/2/checkout", json={"member_id": 99})
    assert response.status_code == 404


def test_overdue_includes_the_late_starter_books(client):
    ids = {row["book"]["id"] for row in client.get("/api/overdue").get_json()["overdue"]}
    assert {3, 6} <= ids


def test_create_member(client):
    response = client.post("/api/members", json={"name": "Eve", "email": "eve@example.com"})
    assert response.status_code == 201


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Dracula" in response.data


def test_book_page(client):
    assert client.get("/books/1").status_code == 200


# ---- known problems (xfail) ------------------------------------------------

@pytest.mark.xfail(reason="Known bug: a missing book should return 404")
def test_missing_book_returns_404(client):
    assert client.get("/api/books/9999").status_code == 404
