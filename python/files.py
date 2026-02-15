#read or readline file
"""f=open("F:\demo.txt","r")
dat=f.read()
data =f.readline()
print(data)
data2=f.readline()
print(data2)
data3=f.readline(3)
print(data3)
print(type(data))
f.close()"""
# to write a file
f = open("F:\demo.txt","a")
writes = f.write("you know what ia ma doing")
f.close()