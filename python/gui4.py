import tkinter as tk
from tkinter import scrolledtext

# ------------------ Chatbot Logic ------------------
def get_response(user_input):
    user_input = user_input.lower()

    if "courses" in user_input:
        return "We offer B.Sc, B.Com, B.A, B.Tech, and MBA programs."
    elif "admission" in user_input:
        return "Admissions start from June. You can apply online on our website."
    elif "fees" in user_input:
        return "The average fee is around ₹60,000 per year, depending on the course."
    elif "hostel" in user_input:
        return "Yes, we provide hostel facilities for both boys and girls."
    elif "library" in user_input:
        return "The library is open from 7 AM to 5 PM with 20,000+ books available."
    else:
        return "Sorry, I don’t have an answer for that. Please contact the college office."


# ------------------ GUI ------------------
def send_message(event=None):
    user_input = entry.get()
    if user_input.strip() == "":
        return

    chat_window.config(state=tk.NORMAL)

    # User message (blue)
    chat_window.insert(tk.END, "You: " + user_input + "\n", "user")

    entry.delete(0, tk.END)

    response = get_response(user_input)

    # Bot message (green)
    chat_window.insert(tk.END, "Bot: " + response + "\n\n", "bot")

    chat_window.config(state=tk.DISABLED)
    chat_window.yview(tk.END)


# ------------------ Main Window ------------------
root = tk.Tk()
root.title("College Enquiry Chatbot")
root.geometry("520x500")
root.resizable(False, False)

# Chat display area
chat_window = scrolledtext.ScrolledText(root, wrap=tk.WORD, state=tk.DISABLED, font=("Arial", 11))
chat_window.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Add tags for colors
chat_window.tag_config("user", foreground="blue", font=("Arial", 11, "bold"))
chat_window.tag_config("bot", foreground="green", font=("Arial", 11))

# Input field
entry = tk.Entry(root, width=70, font=("Arial", 11))
entry.pack(padx=10, pady=5, side=tk.LEFT, fill=tk.X, expand=True)
entry.bind("<Return>", send_message)

# Send button
send_button = tk.Button(root, text="Send", command=send_message, bg="lightblue", font=("Arial", 11, "bold"))
send_button.pack(padx=10, pady=5, side=tk.RIGHT)

root.mainloop()