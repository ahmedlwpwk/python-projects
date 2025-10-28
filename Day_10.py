def format_name(fName,lName):
   f=fName.title()
   l=lName.title()
   return f" {f} {l} "

f=input("Enter your first name")
l=input("Enter your last name")
print(format_name(f,l))