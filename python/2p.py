import tkinter as tk

# Questions and Answers
info = {
    "courses": "UG: B.Sc (CS), B.Com, BA, BBA\nPG: M.Sc (CS), MBA, M.Com",
    "fees": "UG Fees: Rs. 45,000/year\nPG Fees: Rs. 65,000/year",
    "hostel": "WiFi, Mess, Gym\nHostel Fees: Rs. 30,000/year",
    "library": "Open: 9 AM – 6 PM\nBooks: 20,000+\nDigital: Yes",
    "admission": "Test + Interview\nStart: June\nWebsite: www.college.edu"
}

# Function when user asks something
def ask():
    q = entry.get().lower()     # get text
    entry.delete(0, tk.END)     # clear box
    a = info.get(q, "Ask about: courses, fees, hostel, library, admission.")
    chat.insert(tk.END, f"You: {q}\nBot: {a}\n\n")

# Main window
root = tk.Tk()
root.title("College Chatbot")

# Chat screen
chat = tk.Text(root, width=60, height=20)
chat.pack()

# Entry box
entry = tk.Entry(root, width=40)
entry.pack(side=tk.LEFT, padx=5, pady=5)

# Ask button
tk.Button(root, text="Ask", command=ask).pack(side=tk.LEFT)

root.mainloop()
