Step 1: Create a module
# mymodule.py
def greet(name):
    return f"Hello, {name}!"

def add(a, b):
    return a + b

Step 2: Save the module

Save as mymodule.py in the same folder as your main program.

Step 3: Import and use
# main.py
import mymodule

print(mymodule.greet("Alice"))
print(mymodule.add(5, 3))
