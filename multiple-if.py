height=int(input("Your height is :"))
bill=0
if height>120:
    print("you can ride")
    age=int(input("your age is:"))
    if age<=12:
         bill=5
         print("Please Pay 5$.")

    elif age<=18:
        bill=7
        print("Please Pay 7$.")
    elif age<22:
        bill=10
        print("you pay 10$.")
    else:
        bill=12
        print("please pay 12$.")
    wants_photo=input("y or no?")
    if wants_photo=="y":
        bill+=3
    print(f"your bill is:{bill}")

else:
    print("You can not ride")
