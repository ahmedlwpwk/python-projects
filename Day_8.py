""" def greet():
    print("hello")
    print("hello")
    print("hello")

greet() """


""" def greet_with_name(name):
    print(f"Hello {name}")

greet_with_name("ahmed") """




""" def life_in_weeks(age):

    a=(90-age)*52
    print(f"You have {a} weeks left.")
x=int(input("Enter your age"))
life_in_weeks(x) """




""" def info(name,age):
    print(f"Hello {name}\n"+f"your age is {age}")
info("ahmed",23) """



""" def info(name,age):
    print(f"Hello {name}\n"+f"your age is {age}")
info(age=10,name="ahmed") """




""" def calculate_love_score(name1,name2):
    #"you love"
    total_true=0
    total_love=0
    sum=name1.lower()+name2.lower()
    for letter in sum:
        if letter=="t" or letter=="r" or letter=="u" or letter=="e":
            total_true+=1
        if letter=="l" or letter=="o" or letter=="v" or letter=="e":
            total_love+=1
    
    print(str(total_true)+str(total_love))
n1=input("Enter name 1")
n2=input("Enter name 2")
calculate_love_score(n1,n2) """






#encryption and decryption functions

""" def encrypt(word,shift_number):
    # "hello"
    encrypted_word=""
    alphapets=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
    for letter  in word.lower():
        
                         index=alphapets.index(letter) # to find the index of the letter
                         encrypted_word+=alphapets[(index+shift_number)%26]
    return encrypted_word


def decrypt(word,shift_number):
    # "hello"
    decrypted_word=""
    alphapets=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
    for letter  in word.lower():
       
                         index=alphapets.index(letter) # to find the index of the letter
                         decrypted_word+=alphapets[(index-shift_number)] #we use modulo 26 to prevent index error when we shift after z
    return decrypted_word


a=True
while a: 
    choice=int(input("Enter 1 to encrypt and 2 to decrypt: "))
    if choice ==1:
        word_encrypt=input("Enter your word to encrypt: ")
        number_shift=int(input("Enter your shift number: "))
        print(encrypt(word_encrypt,number_shift))
        a= False
    elif choice ==2:
        word_decrypt=input("Enter your word to encrypt: ")
        number_shift=int(input("Enter your shift number: "))
        print(decrypt(word_decrypt,number_shift))
        a= False
    else:
          a=True """


