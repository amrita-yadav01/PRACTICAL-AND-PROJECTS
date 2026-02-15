#Count how many lines are present in a file called data.txt.
"""with open("notepython.txt","r") as f:
    count=0
    for line in f:
        count +=1
print(f"count :{count}")"""
#Read a file line by line and print only the lines that contain the word "Python".
"""with open("notepython.txt","r") as f:
    for line in f:
        if "python" in line:
            print(line)"""
#Create a file numbers.txt and write numbers 1 to 10, one per line.
"""with open("num.txt","w") as f:
    for i in range(1,10):
        f.write(str(i) + "\n")"""
#Read the numbers from numbers.txt and calculate their sum.
"""with open("num.txt","r") as f:
    total = 0
    for line in f:
        total+=int(line.strip())
    print(total)"""
# Merge two files into a third file
"""with open("notepython.txt","r") as f1,open("num.txt","r") as f2:
    data1=f1.read()
    data2=f2.read()

with open("merged.txt","w") as f3:
    f3.write(data1)
    f3.write("\n")
    f3.write(data2)"""






            
