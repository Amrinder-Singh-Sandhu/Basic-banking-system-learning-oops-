from user import Bankuser
from abc import ABC, abstractmethod

class Bankaccount(ABC):
    accounts = []
    next_acc_no = 1001
    def __init__(self,bankuser = None,balance = None):
        
        if bankuser == None:
            name = input("Enter the owner of this account : ")
            bankuser = Bankuser(name)
        if balance == None:
            balance = float(input("Enter the intial balance of the account : "))
            
        self.owner = bankuser
        self._balance = balance
        self.Silent = False
        self.acc_no = Bankaccount.next_acc_no
        self.acc_no = f"A{Bankaccount.next_acc_no}"
        self.owner.accounts.append(self)
        Bankaccount.accounts.append(self)
        
    def deposit(self,owner,amount):
        if owner.user_id == self.owner.user_id:
            self._balance = self._balance + amount
            if self.Silent == False:
                print(f"{amount} deposited in {self.owner.name}'s account")
        else:
                print("You cannot access this account")
                
    @abstractmethod    
    def withdraw(self,owner,amount):
        pass
    
    def show_balance(self, owner):
     if owner.user_id == self.owner.user_id:
        print(f"The account balance of {self.owner.name} is {self._balance}")
     else:
        print("You cannot access this account")
    
    def show_user(self):
        print(f"The owner of the account {self.acc_no} account is {self.owner.name}")
        
    def transfer(self,owner,target,amount):
        self.Silent = True
        target.Silent = True
        
        if owner.user_id == self.owner.user_id:
            if self._balance >= amount:
                self.withdraw(self.owner,amount)
                target.deposit(target.owner,amount)
                print(f"{amount} transferd from {self.owner.name}'s account to {target.owner.name}'s account")
            else:
                print(f"{self.owner.name} doesn't have enough balance") 
        else:
            print("You do not have access to this account to transfer any money")
            
        self.Silent = False
        target.Silent = False
     
    @abstractmethod   
    def proccess_month(self):
        pass
             
class Savings_account(Bankaccount):

    interest_rate = 10
    def __init__(self,bankuser = None,balance= None):
        super().__init__(bankuser,balance)
    
    def withdraw(self,owner,amount):
        if owner.user_id == self.owner.user_id:
            if self._balance>=amount:
                self._balance = self._balance - amount
                if self.Silent == False:
                    print(f"{amount} withdrawn from {self.owner.name}'s account")
            else:
                if self.Silent == False:
                    print("You don't have enough balance")
        else:
            if self.Silent == False:
                print("You cannot access this account")
        
    def add_interest(self,time):
        self.interest = self._balance*self.interest_rate*time/100
        self._balance += self.interest
        print(f"An interest of amount {self.interest} has been issued to your account")
        
    def proccess_month(self):
        self.add_interest(1)
        
class Current_Account(Bankaccount):
    
    overdraft_limit = 5000
    def __init__(self,bankuser = None,balance = None):
        super().__init__(bankuser,balance)
    
    def withdraw(self,owner,amount):
        if owner.user_id == self.owner.user_id:
            new_balance = self._balance - amount
            if new_balance >= -self.overdraft_limit:
                self._balance = new_balance
                if self.Silent == False:
                    print(amount,"withdrawn from ",self.owner.name,"'s account")
            else:
                if self.Silent == False:
                    print("You have exceded the overdraft limit")
        else:
            if self.Silent == False:
                print("You cannot access this account")
                
    def proccess_month(self):
        
        if self._balance < 0:
            overdraft_fee = - self._balance/10
            print(f"An overdraft fee of {overdraft_fee} has been applied to your account")
            self._balance -= overdraft_fee

             