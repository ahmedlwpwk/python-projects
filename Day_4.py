import random

""" r=random.randint(1,10)
print(r) """


""" print(random.random()) """


""" r_float=random.uniform(1,5)
print(r_float) """


""" coin=random.randint(0,1)
if coin==0:
    print("head")
else:
    print("Tail") """




# list
""" clubs=["zamalek","ahly","pyramids"]
clubs.append("degla") #takes one argument only
clubs.extend(["enpi","madrid"])
clubs.insert(4,"ahmed")
clubs.remove("enpi")
clubs.pop()
print(clubs) """


#option 1
""" friends=["ahmed","essam","adhm","mohamed","zizo"]
r=random.choice(friends) # print a random element from given sequence
print(r) 
 """


#option 2
""" r=random.randint(0,4)
print(friends[r]) """



# Nested list
""" fruits=["strawberry","cherries","Apple","pears"]
vege=["spinache","kale","green beans"]
dirty_dozen=[fruits,vege] #Add lists in one list\
print(dirty_dozen[0])
print(dirty_dozen[1])
print(dirty_dozen[0][1][2])
 """





#rock scissors paper
""" rock='''_______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)'''

scissor=''' _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)'''

paper=''' _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)'''

image_list=[scissor,rock,paper]
user_choice=int(input("Type 0 for scissor , 1 for rock or 2 for paper"))
com_choice=random.randint(0,2)
print(image_list[user_choice])
print("Computer chose: \n" + image_list[com_choice])
if user_choice > 2 or user_choice < 0 :
    print("Enter a valid number! you loss")
else:
    if user_choice==0 and com_choice==2 :
        print("you win")
    elif user_choice==2 and com_choice==0 :
        print("you loss")
    elif user_choice > com_choice :
        print("you win")
    elif user_choice == com_choice :
        print("it's draw")   
    else:
        print("you loss")   """   
    




