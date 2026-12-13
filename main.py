
class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Balance cannot be negative!")
        self._balance = value

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive!")

        self.balance = self.balance + amount
        print(f"Successfully deposited {amount}.")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive!")

        if amount > self.balance:
            raise ValueError("Insufficient balance!")

        self.balance = self.balance - amount
        print(f"Successfully withdrew {amount}.")


# Testing the BankAccount class

if __name__ == "__main__":

    account = BankAccount("Ali", 5000)

    print("Account owner:", account.owner)
    print("Initial balance:", account.balance)

    account.deposit(2000)
    print("Balance after deposit:", account.balance)

    account.withdraw(1000)
    print("Balance after withdrawal:", account.balance)

    # Testing negative balance
    try:
        account.balance = -500
    except ValueError as error:
        print("Error:", error)

    print("Final balance:", account.balance)
