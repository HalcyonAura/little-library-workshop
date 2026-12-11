from app.data import load_seed_data


def test_starter_data_is_consistent():
    books, members = load_seed_data()
    by_id = {m["id"]: m for m in members}
    for book in books:
        if book["borrower"] is not None:
            assert book["id"] in by_id[book["borrower"]]["borrowed"]
    for member in members:
        for book_id in member["borrowed"]:
            assert next(b for b in books if b["id"] == book_id)["borrower"] == member["id"]
