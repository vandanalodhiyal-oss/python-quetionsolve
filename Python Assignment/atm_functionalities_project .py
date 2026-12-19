# ATM FUNCTIONALITIES PROJECT------

pin = "54321"
account_number = "1234567890"
account_balance = 1000000

print("Welcome to BOB Bank ATM")
print()

print('''1. Show Account Balance
2. Withdraw Money
3. Deposit Money
4. Change Pin''')

option=input("Enter your option:")


# Show Account Balance-----------

if option=="1":
    user_pin=input("Enter your pin:")
    if pin == user_pin:
        print("Your Account Balance is:" ,account_balance)
    
    else:
            print("Wrong Pin. Plese try again.")

# Withdraw Money-----------

elif option=="2":
     user_pin = input("Enter your pin:")
     if pin == user_pin:
          withdraw_amount = int(input("Enter the amount to withdraw:"))
          if withdraw_amount <= account_balance:
               account_balance -= withdraw_amount
               print("Withdrawal successful. and collect your cash." , withdraw_amount)  
               ans=input("Do you want to check your account balance? (yes/no):")   
               if ans.lower() == "yes":  
                    print("Your Account Balance is:" ,account_balance)
          else:
               print("Insufficient funds.")
     else:
          print("Wrong Pin. Please try again.")

# Deposit Money-----------

elif option=="3":
     account_number_input = input("Enter your account number:")
     if account_number==account_number:
          notes_500=int(input("500*:"))
          notes_200=int(input("200*:"))
          notes_100=int(input("100*:"))

          total_deposit = (notes_500 * 500) + (notes_200 * 200) + (notes_100 * 100)
          print("Total deposit amount:", total_deposit)
          account_balance += total_deposit

          print("Deposit successful.")

# Change Pin-----------

elif option=="4":
     user_pin = input("Enter your pin:")
     if pin == user_pin:
          new_pin = input("Enter your new pin:")
          confirm_pin = input("Confirm your new pin:")
          if new_pin == confirm_pin:
               pin = new_pin
               print("Pin changed successfully.")
          else:
               print("New pin and confirm pin do not match.")
     else:
          print("Wrong Pin. Please try again.")