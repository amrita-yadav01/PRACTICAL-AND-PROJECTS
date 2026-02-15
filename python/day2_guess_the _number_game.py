#guess the number game
import random

enter=input("enter a number: ")
if enter.isdigit():
    enter=int(enter)
    if(enter<=0):
        print("please enter a number greater than 0 next time :)")
        quit()
else:
    print("please enter a digit next time")
    quit()
    
random_number=random.randint(0,enter)
chance=0
#print(random_number)
while True:
    chance+=1
    guess=input("make a guess: ")
    if guess.isdigit():
        guess=int(guess)
    else:
        print("please enter a digit next time")
        continue

    if guess==random_number:
        print("you got it correct!! :)")
        break
    else:
        if guess>random_number:
            print("you were above the number :)")
        else:
            print("you weree below the number :) ")

print("you got it in",chance,"guesses....")
    
    



