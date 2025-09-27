import random
from dataclasses import dataclass, field
from typing import Dict, Optional


@dataclass
class Account:
    holder: str
    balance: int
    password: str
    acc_no: int = field(default_factory=lambda: random.randint(100_000, 999_999))

    def deposit(self, amount: int) -> None:
        self.balance += amount

    def withdraw(self, amount: int) -> bool:
        if amount <= self.balance:
            self.balance -= amount
            return True
        return False


class Bank:
    def __init__(self, name: str):
        self.name = name
        self._accounts: Dict[int, Account] = {}

    def _generate_unique_acc_no(self) -> int:
        """Guarantee unique account numbers."""
        while True:
            num = random.randint(100_000, 999_999)
            if num not in self._accounts:
                return num

    def create_account(self, holder: str, balance: int, password: str) -> Account:
        acc_no = self._generate_unique_acc_no()
        account = Account(holder, balance, password, acc_no)
        self._accounts[acc_no] = account
        return account

    def authenticate(self, name: str, acc_no: int, password: str) -> Optional[Account]:
        account = self._accounts.get(acc_no)
        if account and account.holder == name and account.password == password:
            return account
        return None


class BankCLI:
    def __init__(self, bank: Bank):
        self.bank = bank

    def run(self) -> None:
        print(f"Welcome to {self.bank.name}!\n")
        while True:
            print("1) Create account\n2) Access account\n3) Exit")
            choice = input("Choose an option: ").strip()
            if choice == "1":
                self._create_account()
            elif choice == "2":
                self._access_account()
            elif choice == "3":
                print("Goodbye!")
                break
            else:
                print("Invalid selection.\n")

    def _create_account(self) -> None:
        name = input("Enter your name: ")
        deposit = int(input("Initial deposit amount: "))
        password = input("Set a password: ")
        acc = self.bank.create_account(name, deposit, password)
        print(f"\nAccount created successfully!\n"
              f"Account Holder: {acc.holder}\n"
              f"Account Number: {acc.acc_no}\nBalance: ₹{acc.balance}\n")

    def _access_account(self) -> None:
        name = input("Name: ")
        acc_no = int(input("Account number: "))
        password = input("Password: ")
        account = self.bank.authenticate(name, acc_no, password)
        if not account:
            print("Authentication failed.\n")
            return

        print(f"\nWelcome back, {account.holder}!")
        while True:
            print("1) Deposit\n2) Withdraw\n3) Balance check\n4) Back")
            choice = input("Select: ").strip()
            if choice == "1":
                amount = int(input("Deposit amount: "))
                account.deposit(amount)
                print(f"Deposited ₹{amount}. Balance: ₹{account.balance}\n")
            elif choice == "2":
                amount = int(input("Withdrawal amount: "))
                if account.withdraw(amount):
                    print(f"Withdrew ₹{amount}. Balance: ₹{account.balance}\n")
                else:
                    print("Insufficient funds.\n")
            elif choice == "3":
                print(f"Current balance: ₹{account.balance}\n")
            elif choice == "4":
                break
            else:
                print("Invalid option.\n")


if __name__ == "__main__":
    BankCLI(Bank("Renaissance Digital Bank")).run()
