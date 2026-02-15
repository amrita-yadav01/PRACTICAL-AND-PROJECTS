import random
import string
char="abcdefghijklmnopqrstuvwxyz1234567890.,><!@#$%^&*()_+=-:;"
length=int(input("enter thenumber of lenght"))
password=""
for i in range(length):
    password+=random.choice(char)
print(password)
