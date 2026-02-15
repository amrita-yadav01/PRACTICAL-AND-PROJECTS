"""String Manipulation
Create a program to analyze a user-provided string.
● Count the occurrences of each vowel.
● Reverse the string using slicing.
● Check if the string is a palindrome.
● Use string methods to convert the string to uppercase,
lowercase, and title case."""

"""vowels="AEIOUaeiou"
count =0
name="amruta"
for ch in name:
    if ch in vowels:
        count+=1
print(count)

reversed=name[::-1]
print(reversed)

if name== name[::-1]:
    print("palindrome:")
else :
    print("not palindrome")"""

"""Lists and Their Operations
Create a shopping list application.
● Add items to a list.
● Remove an item if it is purchased (input from the user).

● Sort the list alphabetically.
● Print the list of items after each operation."""
"""list=[]
while True:
    print("choose:")
    print("1.add items")
    print("2.remove an item")
    print("3.sort the item")
    print("4.exit")

    choice=int(input("choose the option"))

    if choice==1:
        items=input()
        list.append(items)
        print("succesfully added the item in list")
        print(f"the list{list}")

    elif choice==2:
        deletes=input("enter the item you want to remove: ")
        if deletes in list:
            list.delete(deletes)
        print("the lsit affter removing the item:",list)

    elif choice==3:
        list.sort()
        print(f"the list after sorting{list}")
    
    elif choice==4:
        print("exiting>>")
        break

    else:
        print("please choose between(1-4)")"""


"""Tuples and Their Applications
Create a program to handle student records.
● Store student details (roll number, name, marks) in a tuple.
● Use tuple unpacking to retrieve the details.
● Create a function that accepts variable-length argument
tuples and calculates the average marks of the students."""


"""tup1=(101,"neha",89)
tup2=(102,"priya",90)
tup3=(103,"ved",99)
rollno,name,marks=tup1
rollno1,name1,marks1=tup2
rollno2,name2,marks2=tup3
print(rollno)
print(name)
print(rollno1)

marks=tup1[2] + tup2[2] + tup3[2]
average = marks/3
print(average)"""


'''Dictionary-Based Application Build a phonebook application.
● Add new contacts to the dictionary.
● Search for a contact by name.
● Update an existing contact’s number.
● Delete a contact.
● Display all contacts in alphabetical order of names.'''
"""dict={}
dict["neha"]=1234567878
dict["priya"]=1234567856
dict["naitik"]=1234567892
dict["sapna"]=12345678908
dict["vikram"]=1234567690
dict["sneha"]=1234567840
dict["sam"]=1234567891
print(dict)
name="neha"
if name in dict:
    print(dict[name])
else:
    print("name is not inth elist")

del dict["neha"]
print(dict)

print(sorted(dict.items()))"""
"""Set Operations.
Perform operations on two sets of student names.
● Create sets for two classes.
● Find the union of both sets (students in either class).
● Find the intersection (students common to both classes).
● Find the difference (students unique to one class).
● Check if a student is part of a set using membership operators."""
"""classa={"neha","priya","vedant","sapna","aman"}
classb={"sneha","priy","ved","sapna","aman"}
print(f"union of two cxlasses{classa|classb}")
print(classa&classb)
print(classa-classb)
print(classb-classa)"""

def n_fac(n):
    result=1
    for i in range(1,n+1):
        result*=i
    return result
num=5
print(n_fac(num))

def r_fact(n):
    if n==0 or n==1:
        return 1
    else:
        return n* r_fact(n-1)
    






