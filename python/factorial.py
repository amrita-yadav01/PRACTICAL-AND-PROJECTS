def factorial_normal(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

print(factorial_normal(5))

#factorial using recursive function
def factorial_recursive(n):
    if n == 0:  # Base case
        return 1
    return n * factorial_recursive(n - 1)

print(factorial_recursive(7))
