TASK1: create a random otp should not contain zeroes

import random

otp = ""

for i in range(6):  
    digit = random.randint(1, 9)  
    otp = otp + str(digit)

print("Generated OTP:", otp)

TASK2:guess the number within 3 chances

import random

number = random.randint(1, 10)

print("Guess the number between 1 and 10")

for i in range(3):
    guess = int(input("Enter your guess: "))

    if guess == number:
        print("Correct! You guessed the number.")
        break
    else:
        print("Wrong guess!")

if guess != number:
    print("You lost! The number was:", number)