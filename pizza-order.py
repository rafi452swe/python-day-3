print("Welcome to python pizza deliveries")
size=input("What size pizza Do you want? s,m or l:")
pepperoni=input("Do You Want to pepperoni on your pizza? y or n: ")
extra_cheese=input("Do You Want Extra cheese? y or n: ")
final_bill=0
if size=="s":
    final_bill+=15
elif size=="m":
    final_bill+=20

elif size=="l":
    final_bill+=25

if pepperoni=="y":
    if size=="s":
        final_bill+=2
    else:
        final_bill+=3

if extra_cheese=="y":
    final_bill+=1

print(f"Your final bill: {final_bill}")





