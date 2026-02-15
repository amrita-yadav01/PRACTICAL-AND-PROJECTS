"""import tkinter as tk
root = tk.Tk()
tk.Checkbutton(root, text="Reading").pack()
tk.Checkbutton(root, text="Singing").pack()
tk.Checkbutton(root, text="Dancing").pack()
root.mainloop()"""
"""import tkinter as tk
root = tk.Tk()
gender = tk.StringVar()

tk.Radiobutton(root, text="Male", variable=gender, value="Male").pack()
tk.Radiobutton(root, text="Female", variable=gender, value="Female").pack()

root.mainloop()"""

from tkinter import *

def show_selection():
    selected = listbox.get(listbox.curselection())
    print(f"Selected item: {selected}")

root = Tk()
root.title("Listbox Example")
root.geometry("300x200")

# Listbox
listbox = Listbox(root)
listbox.pack(pady=20)

# Add items
items = ["Apple", "Banana", "Cherry", "Date", "Grapes"]
for item in items:
    listbox.insert(END, item)

# Button to show selected item
"""btn = Button(root, text="Show Selected", command=show_selection)
btn.pack(pady=10)"""

root.mainloop()
