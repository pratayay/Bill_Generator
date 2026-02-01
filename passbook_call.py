import Pass_Book

print("Bank Menu\n")
print("1: Withdraw from Passbook\n2: Deposit to Passbook\n3: Check Balance")
q=int(input(("Input your choice: ")))

if q==1:
    Pass_Book.withdraw_passbook()
elif q==2:
    Pass_Book.deposit_passbook()
elif q==3:
    Pass_Book.Balance_check()
elif q not in [1,2,3]:

    print("Invalid Input")
else:
    print("retry")