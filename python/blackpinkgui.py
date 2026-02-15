from tkinter import *
from PIL import Image,ImageTk
root = Tk()
root.geometry("1180x900")
#root.maxsize(600,700)
#root.minsize(200,800)
root.title("blackpink gui")
#for png
"""photos=PhotoImage(file=".vscode\download.png")
hello=Label(root,image=photos)
hello.pack()"""
# for other file
photo=Image.open(".vscode/images.jpeg")
image=ImageTk.PhotoImage(photo)
hello=Label(root,image=image)
hello.pack()
fello=Label(root,text="""Members
The group consists of four members, who also have prominent solo careers: 
Jisoo (Kim Ji-soo): A vocalist and visual, born in South Korea.
Jennie (Jennie Kim): A rapper and vocalist from South Korea who was the first member to debut solo.
Rosé (Roseanne Park): The main vocalist, born in New Zealand and raised in Australia.
Lisa (Lalisa Manobal): The main dancer and rapper, originally from Thailand. """,bg="pink",fg="black" , font=("bold",15),padx=115,pady=134)
fello.pack(side=BOTTOM,anchor="sw",fill=X)
root.mainloop()

