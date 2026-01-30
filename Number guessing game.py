import random

number=random.randint(1,10)

while True:
    guess=int(input("Guess a number betweein 1 to 10:"))
    
    if guess==number:
        print("Congratulations! you guessed right number")
        break
    else:
        print("Try again!")
            
 