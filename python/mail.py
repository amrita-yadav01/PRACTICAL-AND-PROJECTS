import re

text = input("Enter text: ")
emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)

print("Found Emails:")
for e in emails:
    print("-", e)