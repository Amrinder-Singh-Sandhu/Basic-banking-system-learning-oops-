class Bankuser:

    next_user_id = 1001

    def __init__(self, name=None):

        if name is None:
            name = input("Enter user name : ")

        self.name = name

        self.user_id = f"U{Bankuser.next_user_id}"
        Bankuser.next_user_id += 1
        self.accounts = []
    
    def show_details(self):
        print("User name : ",self.name)
        print("Total no. of accounts : ",len(self.accounts))
            
        total_balance = 0
            
        for acc in self.accounts:
            print(f"Account No. : {acc.acc_no}")
            print(f"Account type : {type(acc).__name__}")
            print(f"Account balance : {acc._balance}")
            total_balance += acc._balance
        print(total_balance)