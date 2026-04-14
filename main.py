import random

easy_words=["apple","mango","dog","money","india"]
medium_words=["python","planet","solar system","tablet","mobile"]
hard_words=["elephant","Microsoft","computer","earth","student"]

print("Welcome to the Password Guessing Game")
print("Choose a difficulty level: easy, medium or hard ")

level=input("Enter difficulty: ").lower()
if level=="easy":
    secret=random.choice(easy_words)
elif level=="medium":
    secret=random.choice(medium_words)
elif level=="hard":
    secret=random.choice(hard_words)
else:
    print("Invalid choice. Defaluting to easy level")
    secret=random.choice(easy_words)
attempts=0
print("\n Guess the secret password")

while True:
    guess=input("Enter your guess: ").lower()
    attempts+=1

    if guess==secret:
        print(f"Congratulations! you guessed it in {attempts} attempts.")
        break
    hint=""
    for i in range(len(secret)):
        if i<len(guess)and guess[i]==secret[i]:
            hint+=guess[i]
        else:
            hint+="_"
    print("Hint:",hint)
print("Game over")