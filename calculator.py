def calculator(n1,n2,operator):
    if operator== "+":
        return n1+n2
    elif operator== "-":
        return n1-n2
    elif operator== "*":
        return n1*n2
    elif operator == "/":
        return n1/n2

status=True
while status:
    a=int(input("Enter your first number: "))
    o=input("Enter your operator")
    b=int(input("Enter your second number: "))
    print(calculator(a,b,o))
    choice=input("Do you want another operation: ")
    if choice=="no":
        status=False
