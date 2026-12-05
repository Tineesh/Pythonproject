from calc import calc



i = 0
while i < 3:
    name = input("Enter your name: ")
    password = input("Enter your password: ")
    
    if name == "Tineesh" and password =="Tin@123":
        print("Login sucessfully:")
        w_amount = int(input("Enter the amount to withdraw: "))
        obj=calc()
        obj.amountbalance(amount=w_amount)
        break
    else:
        print("Invalid username or password. Please try again.")
        i += 1


