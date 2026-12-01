"""Interactive entry point for the educational banking demo."""

from decimal import Decimal, InvalidOperation

from banking import Account, Bank


def _read_amount(prompt: str) -> Decimal:
    try:
        return Decimal(input(prompt).strip())
    except InvalidOperation as error:
        raise ValueError("Enter a valid decimal amount.") from error


def _print_account(account: Account) -> None:
    print(
        f"Account {account.account_id} | {account.owner} | "
        f"Balance: {account.balance:.2f} units"
    )


def main() -> None:
    bank = Bank()
    print("Tech-M Banking Project (educational in-memory demo)")

    while True:
        print(
            "\n1. Create account\n"
            "2. Check balance\n"
            "3. Deposit\n"
            "4. Withdraw\n"
            "5. Transfer\n"
            "6. List accounts\n"
            "0. Exit"
        )
        choice = input("Select an option: ").strip()

        try:
            if choice == "1":
                account = bank.create_account(input("Account owner: "))
                print(f"Created account {account.account_id}.")
            elif choice == "2":
                _print_account(bank.get_account(input("Account ID: ")))
            elif choice == "3":
                account_id = input("Account ID: ")
                account = bank.deposit(account_id, _read_amount("Amount: "))
                print(f"Deposit complete. Balance: {account.balance:.2f} units")
            elif choice == "4":
                account_id = input("Account ID: ")
                account = bank.withdraw(account_id, _read_amount("Amount: "))
                print(f"Withdrawal complete. Balance: {account.balance:.2f} units")
            elif choice == "5":
                source_id = input("From account ID: ")
                destination_id = input("To account ID: ")
                source, destination = bank.transfer(
                    source_id, destination_id, _read_amount("Amount: ")
                )
                print(
                    f"Transfer complete. {source.account_id}: {source.balance:.2f}; "
                    f"{destination.account_id}: {destination.balance:.2f} units"
                )
            elif choice == "6":
                accounts = bank.list_accounts()
                if not accounts:
                    print("No accounts have been created.")
                for account in accounts:
                    _print_account(account)
            elif choice == "0":
                print("Goodbye.")
                return
            else:
                print("Choose one of the listed options.")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
