import random
""" fruits=["apple","peach","pear"]
for fruit in fruits:
    print(fruit)
    print(fruit + " pie")
print(fruits) """






""" student_scores=[20,10,55,44,88,77,99,66,22,33,11,78]
sum=0
for score in student_scores:
    sum+=score
print(sum)
print(max(student_scores))
print(min(student_scores))

max_score=0
for i in student_scores:
    if i > max_score:
        max_score=i
print(max_score) """


""" sum=0
for i in range(1,101):
    sum+=i
print(sum) """




# Easy
""" letters=["a","b","c","d","e","f","g","h","j"]
symbols=["!","@","#","$","%","&","*"]
numbers=[1,2,3,4,5,6,7,8,9]
password=""
print("Welcome to the PyPassword Generator!")
l=int(input("How many letters would you like?\n"))
s=int(input("How many symbols would you like?\n"))
n=int(input("How many numbers would you like?\n"))
for i in range (1,l+1):
        let=random.choice(letters)
        password+=let
for i in range (1,s+1):
        sym=random.choice(symbols)
        password+=sym
for i in range (1,n+1):
        num=str(random.choice(numbers))
        password+=num


print(password)
 """




#Hard

""" letters=["a","b","c","d","e","f","g","h","i","j","k","l"]
symbols=["!","@","#","$","%","&","*"]
numbers=[1,2,3,4,5,6,7,8,9]
password=[]
final_password=""
print("Welcome to the PyPassword Generator!")
l=int(input("How many letters would you like?\n"))
s=int(input("How many symbols would you like?\n"))
n=int(input("How many numbers would you like?\n"))

for i in range (1,l+1):
        let=random.choice(letters)
        password.append(let)
for i in range (1,s+1):
        sym=random.choice(symbols)
        password.append(sym)
for i in range (1,n+1):
        num=str(random.choice(numbers))
        password.append(num)
random.shuffle(password)
for char in password:
        final_password+=char
print(final_password) """





