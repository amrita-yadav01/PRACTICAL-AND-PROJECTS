#choose your own adventure game......
print("welcome to the choose your own adventure game....")
name=input("Type your name here: ")
print(name,"welcome to the choose your own adventure game....")

choose=input("you are on a dirt road,it has come to an end,you can go to left or right.which way would you like to go?? ").lower()
if choose=="left":
    answer=input("you come to a river,you can walk around it or swim across: ").lower()
    if answer=="swim":
        print("you swam across the river you were eaten by alligator: ")
        print("you lose :(")
    elif answer=="walk":
        print("you walked for many kilometers ,ran out of water ")
        print("you lose the game :(")
    else:
        print("type a valid answer>>>")
        

elif choose=="right":
    answer=input("you came to a bridge,it looks wobbly,do you want to cross or head back,choose(head/back): ").lower()
    if answer=="back":
        print("you go back and lose.")
        print("you lose :(")
    elif answer=="head":
        answer=input("you cross the bridge ,and meet the stranger.do you talk to them?(yes/no)").lower()
        if answer=="yes":
            print("You talk to stranger,they gave you a gold...")
            print("you Win :)")
        elif answer=="no":
            print("you ignore the stranger ")
            print("you lose :(")
        else:
            print("type a valid answer...")

    
    else:
        print("type a valid answer>>>")


else:
    print("type a valid answer>>>")