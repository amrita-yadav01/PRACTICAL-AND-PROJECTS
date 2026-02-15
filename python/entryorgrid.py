from tkinter import *
root=Tk()
def defs():
    print(StringVar().get())
    print(StringVar().get())
root.geometry("500x500")
l1=Label(root,text="username")
l2=Label(root,text="pasword")
l1.grid()
l2.grid(row=1)
userentry=Entry(root,textvariable=StringVar())
passentry=Entry(root,textvariable=StringVar())
userentry.grid(row=0,column=1)
passentry.grid(row=1,column=1)
btn=Button(text="press",command=defs).grid()

root.mainloop()


