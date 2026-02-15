
import random
computer_wins=0
user_wins=0

options=["rock","paper","scissors"]
           
while True:
    user_input=input("enter rock/paper/scissors or q to quit :").lower()
    if user_input=="q":
        break

    if user_input not in options:
        print("please enter rock/paper/scissors only")
        continue

    random_number=random.randint(0,2)

    computer_pick=options[random_number]

    print("computer picked",computer_pick +".")

    if user_input == computer_pick:
        print("It's a tie!")
    elif (user_input == "rock" and computer_pick == "scissors") or \
         (user_input == "paper" and computer_pick == "rock") or \
         (user_input == "scissors" and computer_pick == "paper"):
        print("You won! :)")
        user_wins += 1
    else:
        print("You lost :(")
        computer_wins += 1

print("you won",user_wins,"times")
print("computer won",computer_wins,"times")
print("thankyou so much for playing")
print("goodbye:)")

  


           

         