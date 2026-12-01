import unittest
from decimal import Decimal

from banking import Bank


class BankTests(unittest.TestCase):
    def setUp(self) -> None:
        self.bank = Bank()
        self.alice = self.bank.create_account("Alice")
        self.bob = self.bank.create_account("Bob")

    def test_deposit_and_withdraw_update_balance(self) -> None:
        self.bank.deposit(self.alice.account_id, "25.50")
        account = self.bank.withdraw(self.alice.account_id, Decimal("5.25"))

        self.assertEqual(account.balance, Decimal("20.25"))

    def test_transfer_updates_both_accounts(self) -> None:
        self.bank.deposit(self.alice.account_id, "40.00")

        source, destination = self.bank.transfer(
            self.alice.account_id, self.bob.account_id, "12.50"
        )

        self.assertEqual(source.balance, Decimal("27.50"))
        self.assertEqual(destination.balance, Decimal("12.50"))

    def test_failed_transfer_leaves_both_accounts_unchanged(self) -> None:
        self.bank.deposit(self.alice.account_id, "10.00")

        with self.assertRaisesRegex(ValueError, "Insufficient funds"):
            self.bank.transfer(self.alice.account_id, self.bob.account_id, "15.00")

        self.assertEqual(self.bank.get_account(self.alice.account_id).balance, Decimal("10.00"))
        self.assertEqual(self.bank.get_account(self.bob.account_id).balance, Decimal("0.00"))

    def test_invalid_amounts_are_rejected(self) -> None:
        for amount in ("0", "-1.00", "1.001", "NaN", "Infinity"):
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    self.bank.deposit(self.alice.account_id, amount)

    def test_empty_owner_name_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "cannot be empty"):
            self.bank.create_account("   ")


if __name__ == "__main__":
    unittest.main()
