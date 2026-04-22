class BankAccount:
    defaultAccNumber = 1

    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        self.accountNumber = BankAccount.defaultAccNumber
        BankAccount.defaultAccNumber += 1

        print("Account created for", self.name)
        print("Balance:", self.balance, "\n")

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough balance!")
        else:
            self.balance -= amount
            print("Withdrawn:", amount)

    def getBalance(self):
        print("Balance:", self.balance)


#details

name = input("Enter name: ")
balance = float(input("Enter balance: "))

acc = BankAccount(name, balance)

while True:
    print("\n1.Deposit  2.Withdraw  3.Check Balance  4.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        amt = float(input("Amount: "))
        acc.deposit(amt)

    elif choice == "2":
        amt = float(input("Amount: "))
        acc.withdraw(amt)

    elif choice == "3":
        acc.getBalance()

    elif choice == "4":
        break

    else:
        print("Invalid choice")