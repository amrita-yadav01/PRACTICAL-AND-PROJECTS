from tkinter import *

root =Tk()
root.geometry("444x600")
root.title("calculator by amruta")
scvalue = StringVar()
scvalue.set("")
screen=Entry(root,textvar=scvalue,font="lucida 40 bold")
screen.pack(padx=10,pady=10)
f=Frame(root,bg="grey")
b=Button(f,text="9",font="lucida 35 bold")
b.pack(side=LEFT)
f.pack()
b.bind("<Button-1>", click)

f=Frame(root,bg="grey")
b=Button(f,text="8",font="lucida 35 bold")
b.pack(side=LEFT)
f.pack()
b.bind("<Button-1>", click)


f=Frame(root,bg="grey")
b=Button(f,text="7",font="lucida 35 bold")
b.pack(side=LEFT)
f.pack()
b.bind("<Button-1>", click)


root.mainloop()