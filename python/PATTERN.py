#box pattern
for i in range(1,6):
    for j in range(1,6):
        print("*",end=" ")
    print()
#right angle traingale
for i in range(1,6):
    for j in range(i):
        print("*", end=" ")
    print()

#ulta
for i in range(6,0,-1):
    for j in range(i):
        print("*", end=" ")
    print()

#diagonal print
n=6
for i in range(n):
    for j in range(n):
        if i==j:
            print("*",end="")
        else:
            print(" ",end=" ")
    print()

#pyramid
n=6
for i in range(n):
    for j in range(n-i):
        print(" " ,end="")
    for k in range(2*i-1):
            print("*",end="")
    print()


