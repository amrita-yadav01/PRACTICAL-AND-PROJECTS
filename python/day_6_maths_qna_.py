import random
import time
operators=["+","-","*"]
min_range=3
max_range=12
total_questions=10

def generate_questions():
    left=random.randint(min_range,max_range)
    right=random.randint(min_range,max_range)
    choose_operators=random.choice(operators)
    question=str(right)+' '+choose_operators+" "+str(left)
    answer=eval(question)
    return question,answer

input("press enter to start")
print("----------------------------")
wrong=0
start_time=time.time()
for i in range(total_questions):
    question,answer=generate_questions()
    while True:
        ask=input("problem #"+str(i+1)+" "+question+":"+" ")
    
        if ask==str(answer):
            break
        wrong+=1
end_time=time.time()
total_time=round(end_time - start_time,2)
print("----------------------------")
print(f"nice work! you finished in {total_time} seconds")



