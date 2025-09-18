class  icfci:
       def __init__(self):
             self.balance=0
             print("WELCOME TO ICFCI BANK")
       def deposit(self):
             amount=float(input("ENTER DEPOSIT AMOUNT : "))
             self.balance+=amount
             print("\n AMOUNT DEPOSIT : " ,amount)
       def withdraw(self):
             amount=float(input("ENTER AMOUNT TO BE WITHDARW : "))
             if self.balance>=amount:
                    self.balance-=amount
                    print("\n YOUR WITHDREW AMOUNT : " ,amount)
             else:
                    print("\n INSUFFICIENT BALANCE")
       def display(self):
             print("\n TOTAL NET BALANCE IS : " ,self.balance)

# Driver Code
i=icfci()
i.deposit()
i.withdraw()
i.display()
                
