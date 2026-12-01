"""In-memory banking operations for an educational console demo."""

from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from typing import Dict, Tuple, Union

CENT = Decimal("0.01")
ZERO = Decimal("0.00")
AmountInput = Union[Decimal, int, str]


@dataclass(frozen=True)
class Account:
    account_id: str
    owner: str
    balance: Decimal = ZERO


def _validated_amount(amount: AmountInput) -> Decimal:
    try:
        value = amount if isinstance(amount, Decimal) else Decimal(str(amount))
    except (InvalidOperation, ValueError) as error:
        raise ValueError("Enter a valid amount.") from error

    if not value.is_finite():
        raise ValueError("Amount must be a finite number.")
    if value <= ZERO:
        raise ValueError("Amount must be greater than zero.")

    try:
        normalized = value.quantize(CENT)
    except InvalidOperation as error:
        raise ValueError("Amount must be representable to two decimal places.") from error

    if normalized != value:
        raise ValueError("Amount must have no more than two decimal places.")
    return normalized


class Bank:
    """Manage simulated accounts and transfers in memory."""

    def __init__(self) -> None:
        self._accounts: Dict[str, Account] = {}
        self._next_account_number = 100001

    def create_account(self, owner: str) -> Account:
        name = owner.strip()
        if not name:
            raise ValueError("Account owner name cannot be empty.")

        account_id = str(self._next_account_number)
        self._next_account_number += 1
        account = Account(account_id=account_id, owner=name)
        self._accounts[account_id] = account
        return account

    def get_account(self, account_id: str) -> Account:
        try:
            return self._accounts[account_id.strip()]
        except KeyError as error:
            raise ValueError("Account not found.") from error

    def list_accounts(self) -> Tuple[Account, ...]:
        return tuple(self._accounts.values())

    def deposit(self, account_id: str, amount: AmountInput) -> Account:
        account = self.get_account(account_id)
        value = _validated_amount(amount)
        updated = Account(account.account_id, account.owner, account.balance + value)
        self._accounts[account.account_id] = updated
        return updated

    def withdraw(self, account_id: str, amount: AmountInput) -> Account:
        account = self.get_account(account_id)
        value = _validated_amount(amount)
        if value > account.balance:
            raise ValueError("Insufficient funds.")

        updated = Account(account.account_id, account.owner, account.balance - value)
        self._accounts[account.account_id] = updated
        return updated

    def transfer(
        self, source_id: str, destination_id: str, amount: AmountInput
    ) -> Tuple[Account, Account]:
        if source_id.strip() == destination_id.strip():
            raise ValueError("Source and destination accounts must be different.")

        source = self.get_account(source_id)
        destination = self.get_account(destination_id)
        value = _validated_amount(amount)
        if value > source.balance:
            raise ValueError("Insufficient funds.")

        updated_source = Account(
            source.account_id, source.owner, source.balance - value
        )
        updated_destination = Account(
            destination.account_id, destination.owner, destination.balance + value
        )
        self._accounts[source.account_id] = updated_source
        self._accounts[destination.account_id] = updated_destination
        return updated_source, updated_destination
