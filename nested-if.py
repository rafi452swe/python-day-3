height=int(input("Your height is :"))
if height>120:
    print("you can ride")
    age=int(input("your age is:"))
    if age<=12:
         print("Please Pay 5$.")

    elif age<=18:
        print("Please Pay 7$.")
    elif age<22:
        print("you pay 10$.")
    else:
        print("please pay 12$.")

else:
    print("You can not ride")

