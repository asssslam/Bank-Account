class BankAccount:
    def __init__(self, owner_name, starting_balance=0):
        if starting_balance < 0:
            raise ValueError("Starting balance cannot be negative.")

        self.owner_name = owner_name
        self.balance = starting_balance
        self.transaction_history = []

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be greater than zero.")
            return False

        self.balance += amount
        self.transaction_history.append(f"Deposited: {amount:.2f}")
        print(f"New balance: {self.balance:.2f}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
            return False

        if amount > self.balance:
            print("Insufficient funds.")
            return False

        self.balance -= amount
        self.transaction_history.append(f"Withdrew: {amount:.2f}")
        print(f"New balance: {self.balance:.2f}")
        return True

    def show_balance(self):
        print(f"{self.owner_name}'s balance: {self.balance:.2f}")

    def show_transactions(self):
        if not self.transaction_history:
            print("No transactions yet.")
            return

        print("Transaction history:")
        for transaction in self.transaction_history:
            print(f"- {transaction}")

    def transfer(self, other_account, amount):
        if amount <= 0:
            print("Transfer amount must be greater than zero.")
            return False

        if amount > self.balance:
            print("Insufficient funds.")
            return False

        self.balance -= amount
        other_account.balance += amount
        self.transaction_history.append(f"Transferred {amount:.2f} to {other_account.owner_name}")
        other_account.transaction_history.append(f"Received {amount:.2f} from {self.owner_name}")
        print(f"Transferred {amount:.2f} to {other_account.owner_name}.")
        return True


def demo():
    account = BankAccount("Aslam", 100)
    second_account = BankAccount("Mohammed")

    account.show_balance()
    account.deposit(50)
    account.withdraw(30)
    account.withdraw(500)
    account.transfer(second_account, 20)
    account.show_balance()
    second_account.show_balance()
    account.show_transactions()


if __name__ == "__main__":
    demo()
