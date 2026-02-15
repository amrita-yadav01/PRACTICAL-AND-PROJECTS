#reads a file
"""f=open("myfile.txt","r")
text=f.read()
print(text)
f.close()"""

#write in a file
"""f=open("myfile2.txt","w")
f.write("hello my name is amrita yadav i am 17 years old and i am learning python")

f.close()"""

#append a file
"""f=open("myfile2.txt","a")
f.write("and i am learing how to handle a file.....")
f.close()"""

#append a file with diff method without adding close()

with open("myfile2.txt","a") as f:
    f.write("hahahahahhahaa")

#
with open("myfile2.txt","r") as f:
    f.seek(10)
    data=f.read(20)
    print(data)


"""#tell()
with open("myfile3.txt","r") as f:
    f.seek(10)
    print(f.tell())  #output will be (10) it will tell the next file will be reading from where and where is the cursor and returns current cursor position"""

#truncate
"""with open("myfile3.txt","w") as f:
    f.write("if the world was ending i wanna be next to you!!!!!")
    f.truncate(25)   # it tells how many digits or the size of my file i want"""


#Handling File Exceptions
"""try:
    with open("file.txt","r") as f:
        data=f.read()
        print(data)
except FileNotFoundError:
    print("file not found")"""




