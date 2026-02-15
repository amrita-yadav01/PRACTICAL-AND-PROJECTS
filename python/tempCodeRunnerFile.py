import string

pwd = input("Enter password: ")

score = 0
if len(pwd) >= 8: score += 1
if any(c.isdigit() for c in pwd): score += 1
if any(c.isupper() for c in pwd): score += 1
if any(c in string.punctuation for c in pwd): score += 1

levels = ["Weak", "Moderate", "Strong", "Very Strong"]
print("Password Strength:", levels[score-1] if score else "Very Weak")