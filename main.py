def check_balance(balance):
    print("Balance:",balance)

def withdraw(balance):  
    try: 
        amount = int(input("enter amount to withdraw:")) 
    except ValueError:
        print("Please enter a valid number")
        return balance

    if amount<=0:
        print("INVALID AMOUNT")   
        return balance
            
    elif amount > balance : 
        print ("insufficient balance")
        return balance

    else:
        balance = balance - amount   
        print("money withdrawn successfully")   
        history.append(f"withdrawn:Rs{amount}")
        
        return balance


def deposit(balance):
    try: 
        amount = int(input("enter amount to deposit:")) 
    except ValueError:
        print("Please enter a valid number")
        return balance
    
    
    if amount <= 0:
        print("Invalid amount")
        return balance

    balance = balance + amount
    print("Money deposited successfully")
    history.append(f"deposited:Rs{amount}")
   
    return balance    

balance = 1000
transactions = 0
history = []
pin = 1256
attempts = 3

while attempts > 0:
    try:
        entered_pin = int(input("Enter PIN: "))
    except ValueError:
        print("Please enter numbers only")
        continue

    if entered_pin == pin:
        break

    print("Invalid PIN")
    attempts -= 1

if attempts == 0:
    print("Account Blocked")
    exit()
    
while True:
    print("1. Check Balance")
    print("2. Withdraw Money")
    print("3. Deposit Money")
    print("4. Exit")
    print("5. transaction History")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a number")
        continue

    if choice == 1:
        check_balance(balance)

    elif choice ==2:
        old_balance = balance 

        balance = withdraw(balance)

        if balance != old_balance:
            transactions += 1

    elif choice == 3:
        old_balance = balance

        balance = deposit(balance)
        
        if balance != old_balance:
            transactions += 1

    elif choice == 4:
        print("\n----- ATM SUMMARY -----")
        print("Final Balance =", balance)
        print("Transactions =", transactions)
        print("Thank You For Using Our ATM") 
        break

    elif choice == 5:

        print("Transaction History:")
        for item in history:
            print(item)

    else : 
        print("invalid choice")
       