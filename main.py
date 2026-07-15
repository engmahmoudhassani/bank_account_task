def validate_amount_value(amount):
    try:
        amount = float(amount)
        if amount <= 0: raise ValueError
        else: return True
    except ValueError:
        return False
        
users_data = {}



def check_balance(username):
    print(f"Your Balance : {users_data[username]["balance"]} EGP")
    bank_menu(username)
def deposit(username):
    while True:
        amount = input("Enter the amount which you want to add to your account: ")
        if not validate_amount_value(amount):
            print("Enter the valid number..")
            continue
        amount = float(amount)
        users_data[username]["balance"] += amount
        break
    bank_menu(username)

def withdraw(username,transfer=False):
    if transfer: INPUT_MESSAGE = "Enter the amount that you want to transfer: "
    else: INPUT_MESSAGE = "Enter the amount that you want to withdraw from your account: "
    while True:
        amount = input(INPUT_MESSAGE)
        if not validate_amount_value(amount):
            print("Enter the valid number..")
            continue

        amount = float(amount)
        balance = users_data[username]["balance"]

        if amount > balance:
            print("Your balance is insufficient.")
            continue

        users_data[username]["balance"] -= amount
        if transfer: return amount
        break
    bank_menu(username)

def transfer(username):
    sender = username

    while True:
        recipient = input("The recipient's Username: ")

        # check recipient's 
        if recipient == sender: print("A transfer to the same account is not allowed..")
        elif  recipient not in users_data: print("recipient's username is not exist..")
        else: break
            

    
    amount = withdraw(sender,transfer=True) # the amount will be get from user in withdraw func
    users_data[recipient]["balance"] += amount

    bank_menu(username)

def change_password(username):
    while True:
        current = input("Enter the current password: ")
        if current != users_data[username]["password"]:
            print("The password you entered is not matched with the current.")
        else: break

    # new password
    while True:
        new_pass = input("Enter the new password: ")
        if len(new_pass) < 6: print("The password must be at least 6 characters long.")
        else: 
            users_data[username]["password"] = new_pass
            break

    bank_menu(username)
    

    

def bank_menu(username):
    while True:
        print("""========== Bank Menu ========== 
    1. Check Balance 
    2. Deposit 
    3. Withdraw 
    4. Transfer 
    5. Change Password 
    6. Logout""")
        _choice = input("Choose (1/2/3/4/5/6): ")
        if _choice == '1': check_balance(username)
        elif _choice == '2': deposit(username)
        elif _choice == '3': withdraw(username)
        elif _choice == '4': transfer(username)
        elif _choice == '5': change_password(username)
        elif _choice == '6':
            main()
            return
        else: print("Not Valid Input..")
    

def register():

    # get username
    while True:
        In = input("Username: ")
        if  In in users_data: print("This username is already exist.")
        else: 
            username = In
            break
    
    # get password
    while True:
        In = input("Password: ")
        if len(In) < 6: print("The password must be at least 6 characters long.")
        else: 
            password = In
            break
    
    # add new user
    users_data[username] = {
        "password": password,
        "balance": 0
    }
    
    
def login():
    while True:
        username = input("Username: ")
        password = input("Password: ")

        # check username
        if  username not in users_data:
            print("username is not registered.")
            continue
        
        # check password
        if users_data[username]["password"] != password:
            print("password is incorrect.")
            continue
        
        break
    bank_menu(username)





            

def main():
    while True:
        print("""
    1. Register 
    2. Login 
    3. Exit
    """)
        _choice = input("Choose (1/2/3): ")
        if _choice == '1': register()
        elif _choice == '2': login()
        elif _choice == '3': exit()
        else: print("Not Valid Input..")


print("========== Welcome To Python Bank ==========")
main()