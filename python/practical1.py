#student grade calculator

while True:
    total=0
    for i in range(1,6):
        marks=float(input("enter the marks for subject" +str(i) +":"))
        total += marks
    
    average = total / 5

    print("average marks",average)

    if average >=90:
        grade ="A"

    elif average >=75:
        grade ="B"

    elif average>=60:
        grade ="C"

    elif average>=40:
        grade ="D"

    else:
        grade ="F"


    print("grade",grade)




    another=input("do you want to calculate another students grade?").lower()
    if another != "yes":
        print("exiting program.goodbye!!!")
        break
                


    
