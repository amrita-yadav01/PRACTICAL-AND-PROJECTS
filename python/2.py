enter ="amrita"
count = 0

vowels="aeiouAEIOU"

for i in enter:
    if i in vowels:
        count+=1

print(count)


enters ="amruta"
enters = enters.lower()


print("a",enters.count("a"))
print("e",enters.count("e"))
print("i",enters.count("i"))
print("o",enters.count("o"))
print("u",enters.count("u"))



reversed = enters[::-1]
print(reversed)

if enters == reversed:
    print("palindrome")
else:
    print("not palindrome")




