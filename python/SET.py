#create a sets
class_A = {"amrita" , "neha" , "neelam" , "ritu" }
class_B = {"neha" ,"nehal" , "amrita" , "vicky"}
#union of both sets
print("union",class_A|class_B)
#intersection
print("intersection", class_A & class_B )
#difference
print("unique to class a",class_A - class_B)
print("unique to class b",class_B - class_A)
#MEMBERSHIP CHECK
name=input("enter a student name in class A:")
if name in class_A:
    print(name , "is in class A")
else:
    print(name, "is not in class A")
