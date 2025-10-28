# you can conver into dynamic programing using user input statemen
'''Tipu Sultan'''
class Bank :
    bname="ICICI"
    loc="Noida"
    IFSC="icici22556"

    def __init__(self,a,b,c ,pin):
        self.cname=a
        self.addr=b
        self.balance=c
        self.pin=pin
    @classmethod
    def bank_details(cls):
        print(f"Bank name  is : {cls.bname}")
        print(f"Bank Address  is : {cls.loc}")
        print(f"Bank IFSC is : {cls.IFSC}")
    
    def customer_details(self):
        print(f"Customer name is : {self.cname}")
        print(f"Customer Address is : {self.addr}")
        print(f"Customer Bank Balance is : {self.balance}")

    @staticmethod
    def get_bal():
        amount=int(input("enter a amount for deposit"))
        return amount
    
    def password(self):
        passw=int(input("Enter your 4 digit password : "))
        return passw == self.pin
    
    def deposit( self):
        if self.password():
            print("-----Deposit process started-----")
            self.balance +=self.get_bal()
            print("Balance Deposit Succesfully")
            print(f"current  balance is {self.balance}")
        else:
            print("❌ Wrong PIN! Deposit failed")
            

    @staticmethod
    def withdrawl() :
        debit=int(input("Enter a amount for withdraw : "))
        return debit
    def withdraw(self):
        if self.password():
            print("-----Withdraw process is start-----")
            amount=self.withdrawl()
            if amount<= self.balance:
                self.balance -= amount
                print("withdraw succesfully")
                print(f"current balance is {self.balance}")
            else:
                print("insifficent balance")
                print(f"current balnace is {self.balance}")
        else:
            print("❌ Wrong PIN! Deposit failed")
c1 = Bank("Amit", "Delhi", 5000,123)

while True :
    print("Enter----\n 1. for Bank detail\n 2. for Customer Detail\n 3. for deposit \n 4. for Withdraw \n 5. for Exit")
    choice=int(input("Plese anter choice: "))
    if choice==1:
        c1.bank_details()
    elif choice==2:
        c1.customer_details()
    elif choice==3:
        c1.deposit()
    elif choice==4:
        c1.withdraw()
    elif choice==5:
        print("Thanku for visiting")
        break
    else:
        print("Invalis choice")

Bank.bank_details()
c1.customer_details()
c1.password()
c1.deposit()
c1.withdraw()
        
