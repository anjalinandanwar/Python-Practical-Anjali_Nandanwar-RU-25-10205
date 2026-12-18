"""
Name: Anjali Nandanwar
Roll Number: RU-25-10205
Unit: 3
Question Number: 3.1
"""


class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, owner: str, account_number: str, balance: float = 0.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must be 8-12 alphanumeric characters.")
        self.owner = owner
        self._account_number = account_number
        self.__balance = float(balance)
        self.history: list[str] = [f"Opened with balance ₹{self.__balance:.2f}"]
        BankAccount.total_accounts += 1

    @property
    def balance(self) -> float:
        return self.__balance

    @staticmethod
    def validate_account_number(acc_no: str) -> bool:
        return acc_no.isalnum() and 8 <= len(acc_no) <= 12

    @classmethod
    def update_interest_rate(cls, new_rate: float) -> None:
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = new_rate

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self.history.append(f"Deposited ₹{amount:.2f}")

    def withdraw(self, amount: float, overdraft_limit: float = 0.0) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if self.__balance - amount < -overdraft_limit:
            raise ValueError("Insufficient funds (overdraft limit exceeded).")
        self.__balance -= amount
        self.history.append(f"Withdrew ₹{amount:.2f}")

    def transfer(self, target: "BankAccount", amount: float) -> None:
        self.withdraw(amount)
        target.deposit(amount)
        self.history.append(f"Transferred ₹{amount:.2f} to {target._account_number}")


def main() -> None:
    accounts: dict[str, BankAccount] = {}

    while True:
        print("\n=== Multi-Account Banking ===")
        print("1. Create Account  2. Deposit  3. Withdraw  4. Transfer")
        print("5. Update Interest Rate  6. View Summary  0. Exit")
        choice = input("Choice: ").strip()

        try:
            if choice == "0":
                break
            if choice == "1":
                owner = input("Owner name: ").strip()
                acc_no = input("Account number (8-12 alphanumeric): ").strip()
                bal = float(input("Initial balance: ").strip())
                accounts[acc_no] = BankAccount(owner, acc_no, bal)
                print("Account created.")
            elif choice == "2":
                acc_no = input("Account number: ").strip()
                amt = float(input("Amount: ").strip())
                accounts[acc_no].deposit(amt)
                print("Deposit successful.")
            elif choice == "3":
                acc_no = input("Account number: ").strip()
                amt = float(input("Amount: ").strip())
                accounts[acc_no].withdraw(amt, overdraft_limit=500.0)
                print("Withdrawal successful.")
            elif choice == "4":
                src = input("From account: ").strip()
                dst = input("To account: ").strip()
                amt = float(input("Amount: ").strip())
                accounts[src].transfer(accounts[dst], amt)
                print("Transfer successful.")
            elif choice == "5":
                rate = float(input("New interest rate (e.g., 0.05): ").strip())
                BankAccount.update_interest_rate(rate)
                print(f"Interest rate updated to {BankAccount.interest_rate:.2%}")
            elif choice == "6":
                print(f"Total Accounts: {BankAccount.total_accounts} | Rate: {BankAccount.interest_rate:.2%}")
                for acc in accounts.values():
                    print(f"  {acc._account_number} ({acc.owner}): ₹{acc.balance:.2f}")
            else:
                print("Invalid choice.")
        except (KeyError, ValueError) as exc:
            print(f"Error: {exc}")


if __name__ == "__main__":
    main()