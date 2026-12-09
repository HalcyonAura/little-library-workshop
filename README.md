# Little Library

Little Library is a small web app and JSON API for tracking which books in a lending
library are checked out, who has them, and what is overdue.

> **About this project.** This is a practice project for an open source workshop. It
> contains realistic bugs and documentation mistakes. Your job is to find them, fix
> them, and send pull requests. Read [CONTRIBUTING.md](CONTRIBUTING.md) first.

## Features

- Browse and search the catalog
- Check books out to members and return them
- See which books are overdue and what late fees are owed
- Library statistics
- A JSON API (see the [API reference](docs/api.md))

## Library rules

- The loan period is 21 days.
- A member can borrow at most 5 books at a time.
- A book is overdue the day after its due date.
- Late fee: $0.25 per day, capped at $5.00 per book.

## Installation

You need Python 3.9 or newer.

```bash
git clone https://github.com/<your-username>/little-library.git
cd little-library

python -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows (Command Prompt)

pip install -r requirements.txt
```

## Run the app

```bash
python run.py
```

Then open <http://localhost:5001> in your browser. Press `Ctrl+C` to stop the server.

## Run the tests and the linter

```bash
pip install -r requirements-dev.txt
pytest
flake8 app tests run.py
```

Some tests are marked `xfail`. They describe known problems that have not been fixed yet.
Run `pytest -rx` to list them. When you fix one, remove its `@pytest.mark.xfail` line in
the same pull request.

Every push and pull request is checked automatically by GitHub Actions (`.github/workflows/ci.yml`).

## Project layout

```
app/
  __init__.py     creates the Flask app
  library.py      books, members, checkouts, returns, reports
  rules.py        loan length, limits, overdue checks, late fees
  pagination.py   splits lists into pages
  routes.py       JSON API (/api/...)
  web.py          HTML pages
  templates/      HTML templates
data/             starter books and members (JSON)
docs/API.md       API reference
run.py            starts the development server
```

## License

MIT. See [LICENSE](LICENSE).
