from tkinter import *
import time

root = Tk()
root.title("Digital Clock")

def update_time():
    time_now = time.strftime("%H:%M:%S")
    label.config(text=time_now)
    label.after(1000, update_time)

label = Label(root, font=("Arial", 50), bg="black", fg="lime")
label.pack(anchor='center')
update_time()
root.mainloop()