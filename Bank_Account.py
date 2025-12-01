class Bank_Account:
    def __init__(self  , ac_number,name, balance = 0.0):
     self.ac_number = ac_number
     self.name = name
     self.balance = balance 
    def deposit(self , amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: {amount}. New balance: {self.balance}")
        else:
            print("Deposit amount must be positive.")
    def withdraw(self , amount):
           if amount <= self.balance:
               self.balance -= amount
               print(f"Withdrew: {amount}. New balance: {self.balance}")
           else:
               print("Insufficient funds.")
    def ac_info(self):
        print(f"Account Number: {self.ac_number}")
        print(f"Account Holder: {self.name}")
        print(f"Balance: {self.balance}" )
ac = Bank_Account("1234567890", "John Doe", 1000.0)
ac.ac_info()
ac.deposit(500)
ac.withdraw(200)
            