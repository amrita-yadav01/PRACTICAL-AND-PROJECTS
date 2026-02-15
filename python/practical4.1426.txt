name=amruta yadav class=fycs'c',rollno =1426

Tuples and Their Applications

? Store student details (roll number, name, marks) in a tuple.
? Use tuple unpacking to retrieve the details.
? Create a function that accepts variable-length argument
tuples and calculates the average marks of the students.

# adding student info
student1 = (101,"raj",89)
student2 = (102,"riya",90)
student3 = (103,"neha",81)
#unpacking tuple
roll_no ,name, marks =student1
print("rollno:",roll_no ,"name:",name ,"marks:",marks)
#calculate average
total_marks = student1[2] + student2[2] + student3[2]
average = total_marks/3
print("average marks:",average)

o/p:
rollno: 101 name: raj marks: 89
average marks: 86.66666666666667