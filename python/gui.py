from tkinter import *
hello_root = Tk()

#height x width
hello_root.geometry("500x200")

#height , width

hello_root.maxsize(500,200)

hello_root.minsize(100,200)
ands=Label(text="hello this is my first gui prograamme")
ands.pack()

hello_root.mainloop()
