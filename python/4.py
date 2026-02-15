# Student details stored in tuples
stu1 = (101, "raj", 89)
stu2 = (102, "neha", 99)
stu3 = (103, "priya", 100)

# Unpacking and printing details
roll_no, name, marks = stu1
print("Roll No:", roll_no, "Name:", name, "Marks:", marks)

roll_no, name, marks = stu2
print("Roll No:", roll_no, "Name:", name, "Marks:", marks)

roll_no, name, marks = stu3
print("Roll No:", roll_no, "Name:", name, "Marks:", marks)

total_marks =stu1[2] + stu2[2] + stu3[2]
total_marks=total_marks/3
print(total_marks)

