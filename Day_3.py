""" print("welcome to the rollercoaster")
h=int(input("Enter your height"))
if h>=120:
   a=int(input("Enter your age"))
   if a<5:
       print("you can't ride")
   elif a >=5 and a<=10:
        print("please pay $7 ")
        bill=7
   elif a>10 and a<=20:
        print("please pay $10 ")
        bill=10
   else:
        print("please pay $20 ")
        bill=20 
   photo=input("If you want photos enter 'y' and if not enter 'n'")
   if photo=="y":
       bill+=3
       print(f"your final bill is {bill}")

   else:
       print(f"your final bill is {bill}")    
               
else:
    print("you can't ride") """







""" print("Welcome to the python pizza")
size=input("What size pizza do you want ? S , M or L ").lower()
if size=="s" :
    bill =10
elif size=="m":
    bill=20
elif size=="l" :
    bill=30
else:
      print("you entered wrong inputs")
pepp=input("Do you want to add pepperoni ? Y/N ").lower()
if pepp =="y" :
        bill+=10

cheese=input("Do you want extra cheese, Enter y or n ").lower()
if cheese=="y":
      bill+=5
      print(f"Final bill is {bill}")
else:
     print(f"Final bill is {bill}") """






print('''*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_______/
*******************************************************************************''')
print("Welcome to Treasure Island.Your mission is to find the treasure.")
dest=input("Left or right, please enter r for right and l for left: ").lower()
if dest=="l":
    dest2=input("Swim or Wait, Please enter s for swim and w for wait: ").lower()
    if dest2=="w":
        door=input("Which door: Red,Blue or yellow: ").lower()
        if door=="r":
            print("Burned by fire\nGameOver")
        elif door=="b":
            print("Eaten by beasts\nGame Over")
        elif door=="y":
            print("You Win! ")
        else:
            print("Game Over")

    else:
        print("Attacked by trout\nGame Over")


else:
    print("Fall into a hole \nGameOver")



