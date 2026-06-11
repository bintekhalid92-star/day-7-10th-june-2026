'''Create a class ATM.
Private variable:
__balance
Methods:
deposit()
withdraw()
get_balance()
Prevent withdrawing more than available balance.'''

class ATM :
    def __init__(self):
        self.__balance = 0
        
    def deposit(self,depositMoney):
        if depositMoney > 0:
            self.__balance += depositMoney
            print (f"\nyour current amount is : {self.__balance} ")
        
    def withDraw(self,Amount):
        if self.__balance < Amount:
            print("insufficiant balance !")
        else:
            self.__balance = self.__balance - Amount
            print(f"\nyour current balance : {self.__balance}")
            
    def get_balance(self):
        print(f"your current balance is {self.__balance}")        
        
atm=ATM()
'''atm.deposit(5000)
atm.withDraw(70)
print(atm.get_balance())'''

while True:
    print("\n===== ATM MENU =====")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = int(input("Enter amount to deposit: "))
        atm.deposit(amount)

    elif choice == "2":
        amount = int(input("Enter amount to withdraw: "))
        atm.withDraw(amount)

    elif choice == "3":
        atm.get_balance()

    elif choice == "4":
        print("Thank you for using ATM!")
        break

    else:
        print("Invalid choice. Try again.")