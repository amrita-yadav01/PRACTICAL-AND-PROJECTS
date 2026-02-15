import tkinter as tk
root = tk.Tk()
root.title("Widget Example")
root.geometry("300x300")

# Label
tk.Label(root, text="Enter your name:").pack()

# Entry
entry = tk.Entry(root)
entry.pack()

# Button
tk.Button(root, text="Submit").pack()

# Frame
frame = tk.Frame(root, bg="lightblue", bd=2, relief="sunken")
frame.pack(pady=5)
tk.Label(frame, text="Inside Frame").pack()

# Listbox
listbox = tk.Listbox(root)
listbox.insert(1, "Python")
listbox.insert(2, "Java")
listbox.insert(3, "C++")
listbox.pack()

# Radiobutton
tk.Radiobutton(root, text="Male", value=1).pack()
tk.Radiobutton(root, text="Female", value=2).pack()

root.mainloop()

