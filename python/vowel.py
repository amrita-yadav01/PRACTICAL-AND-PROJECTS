sentence = "today is tuesday"
vowels= "aeiouAEIOU"
count=0
for char in sentence:
    if char in vowels:
        count+=1
print("the no of vowels in sentence",count)