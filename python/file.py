import random
import pickle
with open("questions.txt","r") as f:
    lines = f.readlines()

questions=[line.strip().split("|") for line in lines]
random.shuffle(questions)
score = 0
user_answers = {}

for q, a in questions:
    print(q)
    ans = input("Your answer: ")
    user_answers[q] = ans
    
    if ans.lower() == a.lower():
        score += 1

