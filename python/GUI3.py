"""from tkinter import *
root = Tk()
root.geometry("500x500")
photos=PhotoImage(file="d:\WhatsApp Image 2024-01-18 at 18.23.59_c5feb802.jpg")

photolabel=Label(root,image=photos)
photolabel.pack()


root.mainloop()"""

# for jpg photo
from tkinter import *
from PIL import Image ,ImageTk
root =Tk()
root.geometry("1200x400")
image =Image.open(r"d:\WhatsApp Image 2024-01-18 at 18.24.06_42a6f0da.jpg")
photo = ImageTk.PhotoImage(image)
label = Label(root, image=photo)
label.pack()
root.mainloop()
