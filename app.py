#operations
operations=(
    "1.Balance enquiry \n"
    "2.Withdrawal \n"
    "3.Deposit \n"
    "4.Transfer \n"
    "5.Mini statement \n"
    "6.Logout"
)

#account table
account_table={
    12345:"abcd",
    12346:"abce"
}
users_table={
    12345:["madhu","madhu@gmail.com",1000],
    12346:["neha","neha@gmail.com",500]
}

#login function
def login(account:int,password:str):
    #check whether account number is present in accounts table or not
    if account in account_table:
        if password==account_table[account]:
            print("User successfully login to codegnan ATM")
            return True
        else:
            print("Please check your login credentials")
    else:
        print("User not found")
    return False
    

#operation implementation
#balance function definition
def balance(account:int):
    if account in users_table:
        amount=users_table[account][2]
        return f"Current balance is{amount}"
    else:
        return "User not found"

#withdrawal function definition
def withdraw(account:int,amount:int):
    if account in users_table:
        curr_amount=users_table[account][2]
        if curr_amount>=amount:
            users_table[account][2]-=amount
            return f"withdrawal successfull and current balance is {users_table[account][2]}"
        else:
            return "Insufficient amount"
    else:
        return "User not found"

#deposit function definition
def deposit(account:int,amount:int):
    if account in users_table:
            users_table[account][2]+=amount
            return f"{amount}deposit successfull and current balance is {users_table[account][2]}"
    else:
        return "User not found"

#transfer function definition
def transfer(account:int, to_account:int,amount:int):
    if account in users_table:
        if to_account in users_table:
            curr_amount=users_table[account][2]
            if curr_amount>=amount:
               users_table[account][2]-=amount
               users_table[to_account][2]+=amount
               return f"{amount}transfer successfull and current balance is {users_table[account][2]}"
            else:
               return "Insufficient amount"
        else:
            return "Receiver user not found"
    else:
        return "User not found"

#mini statement function definition
def ministatement(account:int):
    return "Development under processing....."

#logout function definition
def logout():
    print("User successfully logout")
    exit()


    #main
if __name__=="__main__":
    print("Welcome to codegnan ATM")
    account_no=int(input("Please enter your account number:"))
    password=input("Please enter your password:")
    login_val=login(account=account_no,password=password)
    while login_val:
        print(*operations)
        choice=int(input("Please select your operation:"))

        if choice==1:
                #call balance function                
                print(balance(account=account_no))

        elif choice==2:
                 ##call withdraw function
            withdraw_amount=int(input("please enter your withdraw amount: "))
            print(withdraw(account=account_no,amount=withdraw_amount))
            
        elif choice==3:
                 ##call deposit function
            deposit_amount=int(input("please enter your deposit amount: "))
            print(deposit(account=account_no,amount=deposit_amount))

        elif choice==4:
                 ##call transfer function
            receiver_acc=int(input("Please enter receiver account number:"))
            transfer_amount=int(input("please enter your transfer amount: "))
            print(transfer(account=account_no,to_account=receiver_acc,amount=transfer_amount)) 

        elif choice==5:
                ##call mini statement function
            print(ministatement(account=account_no))

        elif choice==6:
                 ##call logout function
            logout()
        else:
            print("Please select valid operation")
     




