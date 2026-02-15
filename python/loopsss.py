"""ontrol Flow with if, else, and LoopsWrite a program to calculate the
grade of a student based on marks entered.
● Use if-elif-else conditions to assign grades (e.g., A, B, C, D).
● Use a for loop to input marks for 5 subjects and calculate the
average.
● Use a while loop to ask the user if they want to calculate another
student’s grade."""

while True:

    total=0

    for i in range(5):
        marks=int(input(f"enter your marks:{i}"))
        total+=marks
    
    avg=total/5
    print(f"average marks is{avg}")

    if avg>=90:
        grade='A'
    elif avg>=75:
        grade='B'
    elif avg>=45:
        grade='c'
    else:
        grade='F'

    print(f"your grade is:{grade}")

    choice =input("do you want to calculate naother students grade also").lower()
    if choice!="yes":
        print("exiting.......")
