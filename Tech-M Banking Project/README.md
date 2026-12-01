# Tech-M Banking Project

An educational, local-only banking simulation written in Python. It supports
creating in-memory accounts, checking balances, deposits, withdrawals, and
transfers through both a console menu and a FastAPI-powered browser interface.
Amounts use `Decimal` and are limited to two decimal places.

This is not a real banking system: it does not connect to financial
institutions, persist account data, authenticate users, or process real money.
All accounts are cleared when the program exits or the web server restarts.
The web app has no authentication and is intended for local use only. Do not
expose it to a network or enter real credentials or sensitive financial
information.

## Requirements

- Python 3.8 or later
- Dependencies from `requirements.txt`

## Run the browser app

From the repository root, install the dependencies and start the local server:

```sh
python -m pip install -r "Tech-M Banking Project/requirements.txt"
python -m uvicorn web:app --reload --app-dir "Tech-M Banking Project"
```

Open <http://127.0.0.1:8000> in a browser. Interactive API documentation is
available at <http://127.0.0.1:8000/docs>. Stop the server with Ctrl+C.

## Run the console app

From the repository root:

```sh
python "Tech-M Banking Project/main.py"
```

## Run tests

```sh
python -m unittest discover -s "Tech-M Banking Project" -p "test_*.py" -v
```
