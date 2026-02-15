hello=["priya",12,12.34,98,"rayan",'hellno']
#accesing of list
print(hello[0])
print(hello[-1])
print(hello[::2])
print(hello[2::])
print(hello[:2])
print(hello[2:])
#updatng of list
hello[2]="height"
print(hello)
#nesteed list
nest=[[12,23,34],67,89,[78,56]]
print(nest[0][0])
print(nest[3][0])
"""travesing in list"""
for ch in nest:
    print(ch)
#delete in list
del nest[0]
print(nest)
#Removes the first occurrence of a value (not index).
a=hello.remove("hellno")
print(hello)
#pop
b=nest.pop(2)
print(nest)
#list operations
c=[1,2]
d=[3,4]
print(c+d)
print(c*2)
print(3 not in d)
#Built-in List Functions
num=[12,23,34,45,56,67,78,89,90]
print(max(num))
print(min(num))
print(sum(num))
print(len(num))
num.clear()
print(num)
#List Methods
alp=['a','b','d','f','g','y','b','j','w','e']
alp.insert(1,'p')
print(alp)
alp.extend(['*','-'])
print(alp)
alp.pop(1)
print(alp)
alp.sort()
print(alp)
alp.reverse()
print(alp)
alp.count('b')
alp.append(67)
print(alp)
"""A library requires a software solution to efficiently manage its collection of
books. The existing manual system is time-consuming and prone to errors.
The library needs a digital solution that allows librarians to easily add new
books, update existing ones, search for specific titles or authors, and
remove books from the inventory."""



"""library=[]
def add_books():
    title=input("enter the title of the book: ")
    author=input("enter the author name: ")
    library.append({"title":title,"author":author})
    print("book added sucessfully>>>>>")

def view_book():
    if not library:
        print("no books in library")
    else:
        print("the collection of books")
        for i ,book in enumerate(library,start=1):
            print(f"{i}:{book["title"]}by {book['author']}")
        print()

def search_book():
    keyword=input("enter the book or author or title name:")
    found =[for book in book if keyword.lower==book["title"]or keyword.lower==book['author']]"""





    




