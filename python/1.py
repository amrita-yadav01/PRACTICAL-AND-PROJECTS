while True:
    total = 0

    for i in range(1,6):
        marks = int(input(f"enter your marks {i}:"))
        total+=marks

    average = total / 5

    if average >=90:
        grade ="a"
    elif average >=60:
        grade ="b"
    elif average >=40:
        grade ="c"
    elif average >=35:
        grade = "d"
    else:
        grade = "f"

    print("grade",grade)

    choice = input("you want to cal another").lower()
    if choice!="yes":
        print("exiting lavde")
        break
