# Name: Shiwank Trivedi | Roll No: 11385 | Unit: 3 | Question: 3.1
class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, owner, balance=0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6 to 12 digits")
        self._account_number = account_number  # protected
        self.owner = owner
        self.__balance = float(balance)        # private
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return str(number).isdigit() and 6 <= len(str(number)) <= 12

    def deposit(self, amount):
        if amount <= 0: raise ValueError("Deposit must be positive")
        self.__balance += amount
        self.history.append(f"Deposited Rs.{amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0: raise ValueError("Withdrawal must be positive")
        if amount > self.__balance: raise ValueError("Insufficient balance")
        self.__balance -= amount
        self.history.append(f"Withdrew Rs.{amount:.2f}")

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history.append(f"Transferred Rs.{amount:.2f} to {other.owner}")

    def get_balance(self):
        return self.__balance

    @classmethod
    def update_interest_rate(cls, rate):
        if rate < 0: raise ValueError("Rate cannot be negative")
        cls.interest_rate = rate

    def display(self):
        print(f"{self.owner} | A/C: {self._account_number} | Balance: Rs.{self.__balance:.2f}")

a1 = BankAccount("123456", "Aman", 5000)
a2 = BankAccount("654321", "Neha", 2000)
a1.deposit(1000)
a1.withdraw(500)
a1.transfer(a2, 1000)
BankAccount.update_interest_rate(0.05)
a1.display()
a2.display()
print("Total accounts:", BankAccount.total_accounts)
print("Updated interest rate:", BankAccount.interest_rate * 100, "%")
print("Aman transaction history:", a1.history)
