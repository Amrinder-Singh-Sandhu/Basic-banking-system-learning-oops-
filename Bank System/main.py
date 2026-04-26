from menu import menu

app = menu()

while True:
    
    print(" ")
    print("Select 1 to continue to main menu")
    print("Select 2 to end the task")

    user_choice = int(input("Enter the number : "))
       
        
    if user_choice == 2:
        break
    elif user_choice == 1:
        print(" ")
        print("Select 1 to create a User")
        print("Select 2 to create a Account")
        print("Select 3 to perform an action")
        print("select 4 to Go back")
        print(" ")

        choice = int(input("Enter choice: "))

        if choice == 1:
            app.User_creation()

        elif choice == 2:
            app.Account_creation()

        elif choice == 3:
            app.Action_performance()

        elif choice == 4:
            print("Program ended.")
            break

        else:
            print("Invalid choice")

