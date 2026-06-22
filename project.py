

print('''  ,----.
                              ( WOW! )                         .-.
                               `----' _                         \ \
                                     (_)                         \ \
                                         O                       | |
                    |\ /\                  o                     | |
    __              |,\(_\_                  . /\---/\   _,---._ | |
   ( (              |\,`   `-^.               /^   ^  \,'       `. ;
    \ \             :    `-'   )             ( O   O   )           ;
     \ \             \        ;               `.=o=__,'            \
      \ \             `-.   ,'                  /         _,--.__   \
       \ \ ____________,'  (                   /  _ )   ,'   `-. `-. \
        ; '                ;                  / ,' /  ,'        \ \ \ \
        \                 /___,-.            / /  / ,'          (,_)(,_)
         `,    ,_____|  ;'_____,'           (,;  (,,)      jrei
       ,-" \  :      | :
      ( .-" \ `.__   | |
       \__)  `.__,'  |__)  SSt

''')

print("Welcome to Treasure Island."\
"Your mission is to find the treasure")
choice1=input(" You are at a Crossroad ,Where do you want to go? Type left or right?\n").lower()

if choice1=="left":

    choice2=input('you came to lake.There is an island in the middle of the lake Type "Wait" to wait for a boat.Type "Swim" to swim across\n' ).lower()
    if choice2=="wait":

        choice3=input("you arrive the island unharmed.There is House With Three Doors.One Red,One yellow and one blue.Which colour do you want \n").lower()
        if choice3=="red":
            print("Its a room full of fire.Game Over")
        elif choice3=="yellow":
            print("You Found Treasure. You win!")
        elif choice3=="blue":
            print("You Enter room of beasts.Game over ")
        else:
            print("You Choose the door that does not exists! Game over.")
   
    
    else:
        print("You got Attacked by angry Trout.Game Over")

else:
    print("You Fall IntO a hole.Game Over.")

