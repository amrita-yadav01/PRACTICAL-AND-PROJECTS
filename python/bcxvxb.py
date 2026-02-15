"""def happy_birthday(name,age):
    print(f"happy birthday to {name}")
    print(f"you are year {age}")
    print(f"happy birthday to you")
    print()

happy_birthday("naitik",18)
happy_birthday("sapna",18)
happy_birthday("ritu",17)
happy_birthday("sam",18)
happy_birthday("vicky",18)

def invoice_bill(username,amount,due_date):
    print(f"hello {username}")
    print(f"your amount is {amount:.2f}")
    print(f"your due date is{due_date}")
    print(f"thank you for your time.")
    print()

invoice_bill("neelam",10.000,"10-12-2025")
invoice_bill("kajla",20,"12-11-1010")
invoice_bill("jiya",46,"11-11-2019")"""




"""def add(x,y):
    z=x+y
    return z

def sub(x,y):
    z=x-y
    return z
print(add(10,11))
print(sub(10,11))


def name(first,last):
    first =first.capitalize()
    last= last.capitalize()
    return first + " " + last
nammes=name("hello","world")
print(nammes)"""



import sys
import time

def lyrics():
    lines = [
        ("I wanna da-", 0.06),                   
        ("I wanna dance in the lights", 0.05),   
        ("I wanna ro-", 0.07),                   
        ("I wanna rock your body", 0.08),        
        ("I wanna go", 0.08),                    
        ("I wanna go for a ride", 0.068),        
        ("Hop in the music and", 0.07),          
        ("Rock your body", 0.08),                
        ("Rock that body", 0.069),               
        ("come on, come on", 0.035),             
        ("Rock that body", 0.05),                
        ("Rock your body", 0.03),                
        ("Rock that body", 0.049),               
        ("come on, come on", 0.035),             
        ("Rock that body", 0.08),    
    ]

    for_char_delay = [0.5] * len(lines)

    for i, (line, char_delay) in enumerate(lines):
        for char in line:
            print(char, end="")          
            sys.stdout.flush()
            time.sleep(char_delay)       
        print()                          
        time.sleep(for_char_delay[i])   

if __name__ == "__main__":
    lyrics()