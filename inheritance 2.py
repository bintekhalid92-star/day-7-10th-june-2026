'''💡 Challenge for you

Try this:

👉 Create a class BankAccount

deposit()
withdraw()

👉 Child class PremiumAccount

extra bonus deposit (5%)'''

class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"{amount} deposited successfully.")
        else:
            print("Invalid deposit amount!")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{amount} withdrawn successfully.")
        else:
            print("Insufficient balance!")

    def get_balance(self):
        return self.balance


class PremiumAccount(BankAccount):
    def deposit(self, amount):
        if amount > 0:
            bonus = amount * 0.05
            total_deposit = amount + bonus

            super().deposit(total_deposit)

            print(f"Bonus added: {bonus}")
        else:
            print("Invalid deposit amount!")

acc = PremiumAccount("Ali", 1000)
print("Final Balance:",acc.get_balance())

acc.deposit(1000)      # 5% bonus applied
#acc.withdraw(500)      # normal withdrawal

print("Final Balance:", acc.get_balance())