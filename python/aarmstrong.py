#an armstrong number
a=int(input("enter a number here:"))
sum=0
order=len(str(a))
num=a
while a>0:
    digit=a%10
    sum+=digit**order
    a=a//10
if(sum==num):
    print('armstrong')
else:
    print("not armstrong")