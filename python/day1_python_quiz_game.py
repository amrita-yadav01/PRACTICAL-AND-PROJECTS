print("Welcome to a quiz game! ") 

permission=input("Do you want to play the quiz??")

if permission.lower() !="yes":
    quit()

print("Okay lets play!")
count = 0

question1=input("Which company developed the Windows operating system? ")
if question1.lower()=="microsoft":
    print("correct!")
    count+=1
else:
    print("incorrect")

question2=input("What does “HTTP” stand for in a website URL? ")
if question1.lower()=="hypertext transfer protocol":
    print("correct!")
    count+=1
else:
    print("incorrect")

question3=input("Who is known as the father of the computer? ")
if question1.lower()=="charles babbage":
    print("correct!")
    count+=1
else:
    print("incorrect")

question4=input("What is the full form of USB? ")
if question1.lower()=="universal serial bus":
    print("correct!")
    count+=1
else:
    print("incorrect")

question5=input("What does “Wi-Fi” stand for? ")
if question1.lower()=="wireless fidelity":
    print("correct!")
    count+=1
else:
    print("incorrect")

print('your total score is',count)
print("you got "+str((count/5) *100)+"%.")
print("thanks for playing!!!!")




