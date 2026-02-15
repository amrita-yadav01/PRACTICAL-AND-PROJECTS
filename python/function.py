import matplotlib.pyplot as plt
import numpy as np

# Generate 1000 random numbers (normally distributed)
data = np.random.randn(1000)

plt.hist(data, bins=20, color="skyblue", edgecolor="black")
plt.title("Histogram Example")
plt.xlabel("Value Range")
plt.ylabel("Frequency")
plt.show()