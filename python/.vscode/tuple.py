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
