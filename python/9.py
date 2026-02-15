import random
import matplotlib.pyplot as plt 
x=[random.randint(1,51) for _ in range(10)]
y=[random.randint(1,51) for _ in range(10)] 
plt.scatter(x,y,color="red",marker="*",edgecolor="black")
plt.xlabel("numbers") 
plt.ylabel("scatter")
plt.title("scatter plot") 
plt.show()

import random
import matplotlib.pyplot as plt 
x=['a','b','c','d','e']
y=[random.randint(100,200) for _ in range(5)]
plt.bar(x,y,color="red",edgecolor="black")
plt.xlabel("categeries")
plt.ylabel("numbers")
plt.legend("numbers per division")
plt.title("numbers os crying")
plt.show()

import random
import matplotlib.pyplot as plt
x=["a","b","c","d"]
y=[random.randint(1,50) for _ in range(4)]
colors = ['blue', 'green', 'red', 'orange']
plt.pie(y,labels=x,colors=colors)
plt.title("categeries")
plt.show()


import random
import matplotlib.pyplot as plt
x=[random.randint(1,50) for _ in range(10)]
y=[random.randint(1,50) for _ in range(10)]
plt.plot(x,y,color="red",linestyle="-")
plt.title("linegraph")
plt.xlabel("num")
plt.ylabel("changes")
plt.show()


