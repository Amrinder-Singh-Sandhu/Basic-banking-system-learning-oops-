from user import Bankuser
from Accounts import Savings_account,Current_Account,Bankaccount

class menu():
    
    def __init__(self):
        self.users = []
    
    def User_creation(self):
        user = Bankuser()
        self.users.append(user)
        print("User created Succesfully")
    
    def Account_creation(self):
        if len(self.users) == 0:
            print("Please create a user first")
            return
        
        for user in self.users:
            print(f"{user.user_id} : {user.name}")
            
        uid = input("Enter the user id for this account : ").upper()
        
        Selected_user = None
        
        for user in self.users:
            if user.user_id == uid:
                Selected_user = user
                break
        
        print(" ")
        print("Type of Account")
        print("Select 1 for Savings Account")
        print("Select 2 for Current Account")
        
        Choice = int(input("Select The Account type : "))
        
        if Choice == 1:
            Savings_account(Selected_user)
            
        elif Choice == 2:
            Current_Account(Selected_user)
        
        print("Account created succesfully")
        
    def Action_performance(self):
        
        if len(self.users) == 0:
            print("Please create a user first")
            return
        
        for user in self.users:
            print(user.user_id, user.name)
        
        uid = input(" Please Enter user ID: ").upper()
        
        Selected_user = None
        
        for user in self.users:
            if user.user_id == uid:
                Selected_user = user
                break
            
        if Selected_user is None:
            print("Invalid user")
            return
        
        for acc in Selected_user.accounts:
            print(f"Account No. : {acc.acc_no}")
            print(f"Account type : {type(acc).__name__}")
            
        Choosen_account = input("Enter account no. for which you want to procced the Action : ").upper()   
        selected_account = None

        for acc in Selected_user.accounts:
            if acc.acc_no == Choosen_account:
                selected_account = acc
                break
            
        if selected_account is None:
            print("Invalid account")
            return
        
        print(" ")
        print("Actions to perform Are writen below")
        print("Select 1 to withdraw")
        print("Select 2 to deposit")
        print("Select 3 to Transfer")
        print("Select 4 to process monthly function")
        print("Select 5 to check Your Balance")
        print("Select 6 to Check User details")
        print("Select 7 to end task")
        
        choose = int(input("Please choose an Action to perform : "))
        
        if choose == 1:
            amount = float(input("Enter amount you want to withdraw : "))
            selected_account.withdraw(Selected_user,amount)
        
        elif choose == 2:
            amount = float(input("Enter amount you want to withdraw : "))
            selected_account.deposit(Selected_user,amount)   
        
        elif choose == 3:
            for acc in Bankaccount.accounts:
                print(acc.acc_no, acc.owner.name, type(acc).__name__)
            
            target_account = None
            
            Choosen_account = input("Choose an account to transfer money to ").upper()
            
            for acc in Bankaccount.accounts:
                if acc.acc_no == Choosen_account:
                    target_account = acc
                    break
                
            if target_account is None:
                print("Invalid account")
                return
            
            amount = float(input("Enter amount you want to withdraw : "))
            selected_account.transfer(Selected_user,target_account,amount)
            
        elif choose == 4:
            selected_account.proccess_month()
            
        elif choose == 5:
            selected_account.show_balance(Selected_user)
            
        elif choose == 6:
            Selected_user.show_details()
            
        elif choose == 7:
            return
                
        else:
            print("Invalid choice")
        
                