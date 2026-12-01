"""FastAPI service and browser interface for the educational banking demo."""

from decimal import Decimal
from typing import List

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from banking import Account, Bank

app = FastAPI(
    title="Tech-M Banking Project",
    description="Local-only educational banking simulation.",
    version="1.0.0",
)
bank = Bank()


class AccountCreate(BaseModel):
    owner: str


class MoneyRequest(BaseModel):
    amount: Decimal


class TransferRequest(MoneyRequest):
    source_id: str
    destination_id: str


class AccountResponse(BaseModel):
    account_id: str
    owner: str
    balance: Decimal


def _account_response(account: Account) -> AccountResponse:
    return AccountResponse(
        account_id=account.account_id,
        owner=account.owner,
        balance=account.balance,
    )


def _raise_bank_error(error: ValueError) -> None:
    status_code = 404 if str(error) == "Account not found." else 400
    raise HTTPException(status_code=status_code, detail=str(error)) from error


@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def home() -> str:
    return """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Tech-M Banking Project</title>
  <style>
    :root { color-scheme: light; font-family: system-ui, sans-serif; }
    body { max-width: 900px; margin: 2rem auto; padding: 0 1rem; color: #172033; }
    h1 { margin-bottom: .25rem; }
    .notice { padding: .8rem 1rem; background: #fff3cd; border-left: 4px solid #d59b00; }
    main { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1rem; }
    section { border: 1px solid #d7dce5; border-radius: 8px; padding: 1rem; }
    label { display: block; margin: .65rem 0 .25rem; }
    input { box-sizing: border-box; width: 100%; padding: .55rem; }
    button { margin-top: .8rem; padding: .55rem .8rem; cursor: pointer; }
    #output { min-height: 3rem; padding: .8rem; background: #f3f5f8; white-space: pre-wrap; overflow-wrap: anywhere; }
  </style>
</head>
<body>
  <h1>Tech-M Banking Project</h1>
  <p>Educational, in-memory banking demo. No real money is handled.</p>
  <p class="notice"><strong>Demo only:</strong> No authentication or data persistence.
    Do not enter real personal or financial information. Accounts reset when the
    server restarts.</p>
  <main>
    <section>
      <h2>Create account</h2>
      <form id="create-form">
        <label for="owner">Account owner</label>
        <input id="owner" name="owner" required maxlength="100">
        <button>Create</button>
      </form>
    </section>
    <section>
      <h2>Check balance</h2>
      <form id="balance-form">
        <label for="balance-id">Account ID</label>
        <input id="balance-id" name="account_id" required>
        <button>Check</button>
      </form>
    </section>
    <section>
      <h2>Deposit</h2>
      <form id="deposit-form">
        <label for="deposit-id">Account ID</label>
        <input id="deposit-id" name="account_id" required>
        <label for="deposit-amount">Amount</label>
        <input id="deposit-amount" name="amount" type="number" min="0.01" step="0.01" required>
        <button>Deposit</button>
      </form>
    </section>
    <section>
      <h2>Withdraw</h2>
      <form id="withdraw-form">
        <label for="withdraw-id">Account ID</label>
        <input id="withdraw-id" name="account_id" required>
        <label for="withdraw-amount">Amount</label>
        <input id="withdraw-amount" name="amount" type="number" min="0.01" step="0.01" required>
        <button>Withdraw</button>
      </form>
    </section>
    <section>
      <h2>Transfer</h2>
      <form id="transfer-form">
        <label for="source-id">From account ID</label>
        <input id="source-id" name="source_id" required>
        <label for="destination-id">To account ID</label>
        <input id="destination-id" name="destination_id" required>
        <label for="transfer-amount">Amount</label>
        <input id="transfer-amount" name="amount" type="number" min="0.01" step="0.01" required>
        <button>Transfer</button>
      </form>
    </section>
    <section>
      <h2>Accounts</h2>
      <button id="list-accounts" type="button">Refresh account list</button>
    </section>
  </main>
  <h2>Result</h2>
  <pre id="output" role="status" aria-live="polite">Ready.</pre>
  <script>
    const output = document.getElementById("output");
    const show = (value) => {
      output.textContent = typeof value === "string" ? value : JSON.stringify(value, null, 2);
    };
    async function request(url, options = {}) {
      const response = await fetch(url, {
        ...options,
        headers: { "Content-Type": "application/json", ...options.headers },
      });
      const body = await response.json();
      if (!response.ok) {
        throw new Error(body.detail || `Request failed (${response.status})`);
      }
      show(body);
    }
    function values(form) {
      return Object.fromEntries(new FormData(form).entries());
    }
    function onSubmit(formId, action) {
      document.getElementById(formId).addEventListener("submit", async (event) => {
        event.preventDefault();
        const form = event.currentTarget;
        try {
          await action(values(form));
          form.reset();
        } catch (error) {
          show(`Error: ${error.message}`);
        }
      });
    }
    onSubmit("create-form", (data) =>
      request("/api/accounts", { method: "POST", body: JSON.stringify(data) }));
    onSubmit("balance-form", (data) =>
      request(`/api/accounts/${encodeURIComponent(data.account_id)}`));
    for (const operation of ["deposit", "withdraw"]) {
      onSubmit(`${operation}-form`, (data) =>
        request(`/api/accounts/${encodeURIComponent(data.account_id)}/${operation}`, {
          method: "POST",
          body: JSON.stringify({ amount: data.amount }),
        }));
    }
    onSubmit("transfer-form", (data) =>
      request("/api/transfers", { method: "POST", body: JSON.stringify(data) }));
    document.getElementById("list-accounts").addEventListener("click", async () => {
      try {
        await request("/api/accounts");
      } catch (error) {
        show(`Error: ${error.message}`);
      }
    });
  </script>
</body>
</html>"""


@app.get("/api/accounts", response_model=List[AccountResponse])
def list_accounts() -> List[AccountResponse]:
    return [_account_response(account) for account in bank.list_accounts()]


@app.post("/api/accounts", response_model=AccountResponse, status_code=201)
def create_account(request: AccountCreate) -> AccountResponse:
    try:
        return _account_response(bank.create_account(request.owner))
    except ValueError as error:
        _raise_bank_error(error)


@app.get("/api/accounts/{account_id}", response_model=AccountResponse)
def get_account(account_id: str) -> AccountResponse:
    try:
        return _account_response(bank.get_account(account_id))
    except ValueError as error:
        _raise_bank_error(error)


@app.post(
    "/api/accounts/{account_id}/deposit", response_model=AccountResponse
)
def deposit(account_id: str, request: MoneyRequest) -> AccountResponse:
    try:
        return _account_response(bank.deposit(account_id, request.amount))
    except ValueError as error:
        _raise_bank_error(error)


@app.post(
    "/api/accounts/{account_id}/withdraw", response_model=AccountResponse
)
def withdraw(account_id: str, request: MoneyRequest) -> AccountResponse:
    try:
        return _account_response(bank.withdraw(account_id, request.amount))
    except ValueError as error:
        _raise_bank_error(error)


@app.post("/api/transfers")
def transfer(request: TransferRequest) -> dict:
    try:
        source, destination = bank.transfer(
            request.source_id, request.destination_id, request.amount
        )
        return {
            "source": _account_response(source),
            "destination": _account_response(destination),
        }
    except ValueError as error:
        _raise_bank_error(error)
