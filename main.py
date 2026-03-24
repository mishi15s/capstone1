import random
print("Welcome to the Number Guessing Game🔢 ")
n=input("Please enter your name:")
print(f"Hi {n}!Let's start with the game")
compno=random.randint(1,100)
attempts=0
while True:
    userguess=int(input("Enter your guess from 1-100 :"))
    if userguess <0:
        print("❎Invalid input❎ Please enter a number from 1-100")
    elif userguess==compno:
        attempts=attempts+1
        print("Congratulations! You have guessed the number")
        print(f"The answer is {compno}")
        print(f"Guesses taken:{attempts}")
        break
    elif userguess>compno:
        print("Guess smaller number")
        attempts=attempts+1
    elif userguess<compno:
        print("Guess a greater number")
        attempts=attempts+1
    else:
        print("❎Invalid input❎ Please enter a number from 1-100")