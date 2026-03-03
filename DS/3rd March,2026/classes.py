#a class is a blueprint for creating objects
#everytime you create a class, there should be a function immediately activated by calling that clas
#init function(initialize) is the mandatory function that must run in a class

import os
class  BankAccount:
    def __init__(self, owner, pin, balance = 0):
        self.owner_of_account = owner
        self.balance_of_account = balance
        self.__pin = pin
        self.transaction = []
    
    def authenticate(self,pin):
        return self.__pin == pin
    
    def deposit(self, amount):
        if amount > 0:
            self.balance_of_account += amount
            print(f"{amount} deposited succesfully.")
            self.transaction.append(f"Deposited {amount}")
        else:
            print("Inalid deposit ammount")
    
    def withdraw(self, amount):
        if amount > 0 and amount < self.balance_of_account:
            self.balance_of_account = self.balance_of_account - amount
            print(f" {amount} withdrawn succesfully.")
            self.transaction.append(f"Withdrew {amount}")
        else:
            print("Insufficient balance to make this withdrawal")

    def transfer(self, other_account, amount):
        if amount <=0:
            print("Inavalid transfer ammount")
        elif amount <= self.balance_of_account:
            self.balance_of_account -= amount
            other_account.balance_of_account += amount
            print(f"{amount} transferred to {other_account.owner_of_account}")
            self.transaction.append(f"Transferred {amount} to {other_account.owner_of_account}")
            other_account.transaction.append(f"Received {amount} from {self.owner_of_account}")
    
    def show_history(self):
        print("\n Transaction History")
        if not self.transaction:
            print("No transaction history")
        else:
            for i in self.transaction:
                print("-", i)
gabriel = BankAccount('Gabriel', "1234", 3000)
chima = BankAccount("Chima","4231" ,2000)

def login(account):
    attempts = 3
    while attempts > 0:
        pin = input("Enter your pin: ")
        if account.authenticate(pin):
            print("Login Succesfull")
            return True
        else:
            attempts -=1
            print(f"Incorrect Pin. {attempts} left")
    print("Account Locked")
    return False

def menu(account):
    while True:
        choice = input(" 1. Deposit Money\n 2. Withdraw money\n 3. Transfer money\n 4. View Transaction History\n 5. Exit\n")
        if choice == "1":
            amount = float(input("Enter Deposit Amount: "))
            account.deposit(amount)
            os.system('cls')

        elif choice == "2":
            amount = float(input("Enter Withdrawal Amount: "))
            account.withdraw(amount)
            os.system('cls')

        elif choice == "3":
            amount = float(input("Enter Transfer Amount: "))
            account.transfer(chima, amount)
            os.system('cls')

        elif choice == "4":
            account.show_history()
            os.system('cls')

        elif choice == "5":
            print("Exiting...") 
            break
        else :
            print("Invalid entry! Select a number between 1-4")
            

if login(gabriel):
    menu(gabriel)