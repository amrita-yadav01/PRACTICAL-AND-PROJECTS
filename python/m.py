import tkinter as tk

# Simple knowledge base
qa = {
    "courses": "We offer B.Sc (CS), B.Com, BA, and BBA.",
    "fees": "The average yearly fees are Rs. 45,000.",
    "hostel": "We have separate hostels for boys and girls with capacity of 200 each.",
    "library": "Our library has over 20,000 books and e-resources.",
    "admission": "Admissions start from June every year."
}

def ask():
    question = entry.get().lower()
    entry.delete(0, tk.END)
    answer = qa.get(question, "Sorry, I don't know about that.")
    chat.insert(tk.END, "You: " + question + "\n")
    chat.insert(tk.END, "Bot: " + answer + "\n\n")

root = tk.Tk()
root.title("College Chatbot - Module 1")

chat = tk.Text(root, width=60, height=20)
chat.pack()

entry = tk.Entry(root, width=40)
entry.pack(side=tk.LEFT, padx=5, pady=5)

btn = tk.Button(root, text="Ask", command=ask)
btn.pack(side=tk.LEFT)

root.mainloop()
