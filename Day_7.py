import random


print("Welcome to hangman game")
words=["mouse","lion","zamalek","ahly","pyramids"]
placeholder=""
display=""
chosen_word=random.choice(words)
print(chosen_word)

for i in range(1,len(chosen_word)+1):
    placeholder+="_"
print(placeholder)

a=True
while a:
    guess=input("Guess a letter: ").lower()
    for letter in chosen_word:

        if letter==guess:
            display+=letter
        else:
            display+="_"
    if "_" not in display:
        a=False
    print(display)