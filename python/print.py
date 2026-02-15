n=int(input("enter the number of rows:"))
for i in range(1,6):
    for j in range(n-i-1):
        print(" ", end="")
    for k in range(2*i+1):
        print(k,end="")
    print()