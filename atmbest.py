print("====Welcome to ATM====")
pin=int(input("Enter your pin"))
if pin==9865:
    amount=10000
    print("1.Withdraw 2.Balance Enquiry")
    option =int(input("Select your option"))
    if option==1:
        namount=int(input("Enter amount to withdraw:"))
        if namount>amount:
            print("Insufficient Balance")
        else:
            wamount =amount - namount
            printf(f"Please collect your cash")
