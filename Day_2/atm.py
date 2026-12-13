class Atm:
    def __init__(self,amount):
        self.balance = 2000
        self.amount = amount
        

    def withdrow(self):
        if self.amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= self.amount
            print(f"Withdrow successful. New balance: {self.balance}")

    def deposit(self):
        self.balance += self.amount
        print(f"Deposit successful. New balance: {self.balance}")

    def check_balance(self):
        print(f"Your current balance is: {self.balance}")


print("Have a nice day what can i help you with?")
print("Please select the below options:")




print("1. Withdrow")
print("2. Deposit")
print("3. Check balance")
choice = int(input("Enter your choice: "))


if choice == 1:
    amount = int(input("Enter the amount: "))
    obj = Atm(amount)
    obj.withdrow()
elif choice == 2:
    amount = int(input("Enter the amount: "))
    obj = Atm(amount)
    obj.deposit()
elif choice == 3:   
    obj=Atm()
    obj.check_balance()