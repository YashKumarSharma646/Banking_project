# We import the 'json' module to work with JSON files for saving data.
import json
# We import the 'os' module to check if the data file exists.
import os

class BankAccount:
    """
    Represents a single bank account.
    """
    def __init__(self, account_number, holder_name, balance=0):
        # The constructor initializes a new account.
        self.account_number = account_number
        self.holder_name = holder_name
        # '__balance' is a private attribute (encapsulation).
        self.__balance = balance

    def deposit(self, amount):
        """Adds funds to the account."""
        if amount > 0:
            self.__balance += amount
            print(f"Deposited Rs.{amount:.2f}. New Balance: Rs.{self.__balance:.2f}")
            return True
        else:
            print("Deposit amount must be positive!")
            return False

    def withdraw(self, amount):
        """Removes funds from the account."""
        if amount > 0:
            if amount <= self.__balance:
                self.__balance -= amount
                print(f"Withdrew Rs.{amount:.2f}. New Balance: Rs.{self.__balance:.2f}")
                return True
            else:
                print("Insufficient balance!")
                return False
        else:
            print("Withdrawal amount must be positive!")
            return False

    def check_balance(self):
        """Returns the current account balance."""
        return self.__balance

    def to_dict(self):
        """Converts the account object into a dictionary for JSON serialization."""
        return {
            "account_number": self.account_number,
            "holder_name": self.holder_name,
            "balance": self.__balance
        }

    @staticmethod
    def from_dict(data):
        """Creates a BankAccount object from a dictionary."""
        return BankAccount(data["account_number"], data["holder_name"], data["balance"])

    def __str__(self):
        """Defines the string representation of the object."""
        return f"Account No: {self.account_number} | Holder: {self.holder_name} | Balance: Rs.{self.__balance:.2f}"

class BankManager:
    """
    Manages all bank accounts and handles file operations.
    """
    def __init__(self, filename="accounts.json"):
        self.filename = filename
        # Load existing accounts when the manager is initialized.
        self.accounts = self.load_accounts()

    def load_accounts(self):
        """Loads accounts from the JSON file."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    data = json.load(f)
                    # We use a dictionary to store accounts for quick lookup by number.
                    return {acc["account_number"]: BankAccount.from_dict(acc) for acc in data}
            except json.JSONDecodeError:
                # Error handling for a corrupted file.
                print("Error: The accounts file is corrupted. Starting with an empty list.")
                return {}
        # If the file doesn't exist, we start with no accounts.
        return {}

    def save_accounts(self):
        """Saves all accounts to the JSON file."""
        with open(self.filename, 'w') as f:
            # We convert all account objects to dictionaries before saving.
            json.dump([acc.to_dict() for acc in self.accounts.values()], f, indent=4)

    def create_account(self, account_number, holder_name, balance=0):
        """Creates a new account and saves it."""
        if account_number in self.accounts:
            print(f"Error: Account number {account_number} already exists!")
            return None
        
        new_account = BankAccount(account_number, holder_name, balance)
        self.accounts[account_number] = new_account
        self.save_accounts()
        print(f"Account for {holder_name} created successfully!")
        return new_account

    def get_account(self, account_number):
        """Retrieves an account by its number."""
        return self.accounts.get(account_number)

    def deposit(self, account_number, amount):
        """Performs a deposit and saves the changes."""
        account = self.get_account(account_number)
        if account:
            if account.deposit(amount):
                self.save_accounts()
        else:
            print("Account not found!")

    def withdraw(self, account_number, amount):
        """Performs a withdrawal and saves the changes."""
        account = self.get_account(account_number)
        if account:
            if account.withdraw(amount):
                self.save_accounts()
        else:
            print("Account not found!")

    def check_balance(self, account_number):
        """Checks the balance of an account."""
        account = self.get_account(account_number)
        if account:
            print(f"Current balance for account {account_number}: Rs.{account.check_balance():.2f}")
        else:
            print("Account not found!")

def main():
    """
    Main function to run the bank management system menu.
    """
    manager = BankManager()

    while True:
        print("\n--- Bank Management System Menu ---")
        print("1. Create New Account")
        print("2. Deposit Funds")
        print("3. Withdraw Funds")
        print("4. Check Balance")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            account_number = input("Enter new account number: ")
            holder_name = input("Enter account holder's name: ")
            initial_deposit_str = input("Enter initial deposit amount (or press Enter for 0): ")
            try:
                balance = float(initial_deposit_str) if initial_deposit_str else 0
                if balance < 0:
                    print("Initial deposit cannot be negative.")
                else:
                    manager.create_account(account_number, holder_name, balance)
            except ValueError:
                print("Invalid amount. Please enter a number.")

        elif choice == '2':
            account_number = input("Enter account number: ")
            try:
                amount = float(input("Enter amount to deposit: "))
                manager.deposit(account_number, amount)
            except ValueError:
                print("Invalid amount. Please enter a number.")

        elif choice == '3':
            account_number = input("Enter account number: ")
            try:
                amount = float(input("Enter amount to withdraw: "))
                manager.withdraw(account_number, amount)
            except ValueError:
                print("Invalid amount. Please enter a number.")

        elif choice == '4':
            account_number = input("Enter account number: ")
            manager.check_balance(account_number)

        elif choice == '5':
            print("Thank you for using the Bank Management System. Goodbye!")
            break
        
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()
