class BankAccount:
    def __init__(self, initial_balance=0):
        self.__balance = initial_balance
        print(f"finitial balance ${self.__balance}")
    
    def deposit (self, amount):
        if amount>0:
            self.__balance+= amount

            print(f"Deposited ${amount}")
        else:
            print("the amount must be positive")

    def withdraw (self, amount):
        if amount>0:
            self.__balance-= amount
            print(f"withdrawed ${amount}")
        else:
            print("the amount must be positive")

    def check_balance (self):
        print(f"the current balance is {self.__balance}")

account = BankAccount(100)
account.deposit(60)
account.withdraw(50)
account.check_balance()


#1. Encapsulation because this protects the data from being corrupted
#2. So that we can protect and control the data
#3. def interest (self, rate):
#       if amount>0:
#       interest = self.__balance*(rate/100)
#       self.__balance += interest
#       print(f"Interest added: $ {interest:.2f}) 