#normal function
def factorial(n):
    result=1
    for i in range(1,n+1):
        result*=i
    return result
print(factorial(6))

#recursive
def recur(n):
    if n==1 or n==0:
        return 1
    return n*recur(n-1)
print(recur(5))

