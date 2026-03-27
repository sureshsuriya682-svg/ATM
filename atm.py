import random
class ATM:
    balance=5000
    accountnumber=random.randint(100000,999999)
    print("Account Number:",accountnumber)

    def deposit(amount):
         if (amount > 0):
                ATM.balance+=amount
                print("Amount deposited successfully")
         else:
                print("Amount not deposited")
    def withdraw (amount):
        if (amount <=ATM.balance):
            ATM.balance-=amount
            print("Amount withdrawn successfully")
        else:
            print("Insufficient balance!")
    def checkbalance (amount):
        print(" Current Balance:",ATM.balance)



while True:
    print("--Welcome to ATM--")
    print("--1.DEPOSIT--")
    print("--2.WITHDRAW--")
    print("--3.CHECK BALANCE--")
    print("--4.GENETRATE ACCOUNT NUMBER--")
    print("--5.EXIT--")

    choice = int(input("Enter your choice: "))


    if choice == 1:
        atm = float(input("Enter the amount you want to deposit: "))
        ATM.deposit(atm)
    elif choice == 2:
        atm = float(input("Enter the amount you want to withdraw: "))
        ATM.withdraw(atm)
    elif choice == 3:
        ATM.checkbalance(ATM.balance)
    elif choice == 4:
        print("ACCOUNT NUMBER:",ATM.accountnumber)

    elif choice == 5:
        print("THANK YOU FOR USING ATM")
        break
    else:
        print("Please enter a valid choice")









