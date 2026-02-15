import random
import pickle

with open("questions.txt","w") as f:
    f.write("What is the capital of France?|Paris|London|Berlin|Rome|Paris\n")

    f.write("Which planet is known as the Red Planet?|Earth|Mars|Venus|Jupiter|Mars\n")
    f.write("Who developed Python?|Dennis Ritchie|James Gosling|Guido van Rossum|Ken Thompson|Guido van Rossum\n")


with open("questions.txt","r") as f:
    questions=[line.strip().split("|") for line in f]


random.shuffle(questions)

score=0
answers=[]

for q in questions:
    print('\nQ:',q[0])
    print("options:",q[1],q[2],q[3],q[4])
    ans=input('your answer')
    answers.append((q[0],ans))


    if ans.lower()== q[5].lower():
        score += 1


with open("RESPONSE.txt","w") as f:
    for q,a in answers:
        f.write(f"{q} -> {a}\n")
    f.write(f"Score: {score}/{len(questions)}\n")


# Step 5: Save results using pickle
with open("result.pkl", "wb") as f:
    pickle.dump({"score": score, "answers": answers}, f)

# Step 6: Load results back
with open("result.pkl", "rb") as f:
    data = pickle.load(f)

print("\nFinal Score:", data["score"])