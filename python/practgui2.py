from tkinter import *
root=Tk()
root.title("hello gui and welcome")
root.geometry("300x300")
label=Label(root,text="name gui",bg="red",fg="white")
label.grid(row=0,column=0,padx=10, pady=10)
entry=Entry(root)
entry.grid(row=0,column=1,padx=10, pady=10)
root.mainloop()
"""import tkinter as tk
root = tk.Tk()
tk.Label(root, text="Name").grid(row=0, column=0)
tk.Entry(root).grid(row=0, column=1)
root.mainloop()"""
