import tkinter as tk
from tkinter import scrolledtext
from difflib import get_close_matches

# Expanded FAQ
faq = {
    "hello": "Hi there! ",
    "hi": "Hello! ",
    "hey": "Hey! How can I help you?",
    
    "how are you": "I'm doing great  what about you?",
    "what is your name": "I am an AI ChatBot ",
    "your name": "I am your AI assistant ",
    
    "what is python": "Python is a powerful programming language used in AI, web, and data science.",
    "what is ai": "AI means Artificial Intelligence — making machines think like humans.",
    "what is machine learning": "Machine Learning is a part of AI where systems learn from data.",
    "what is programming": "Programming is writing instructions for computers.",
    
    "who made you": "I was created by a developer using Python ",
    "what can you do": "I can answer simple questions and chat with you ",
    
    "tell me a joke": "Why do programmers prefer dark mode? Because light attracts bugs ",
    "joke": "Why did the computer get cold? It left its Windows open ",
    
    "bye": "Goodbye  have a nice day!",
    "goodbye": "See you later "
}

def smart_match(user_message):
    """Try exact match first, then fuzzy match"""
    
    # direct match
    if user_message in faq:
        return faq[user_message]
    
    # fuzzy match
    matches = get_close_matches(user_message, faq.keys(), n=1, cutoff=0.4)
    if matches:
        return faq[matches[0]]
    
    # keyword thinking
    if "python" in user_message:
        return faq["what is python"]
    if "ai" in user_message:
        return faq["what is ai"]
    if "joke" in user_message:
        return faq["joke"]
    
    return " I didn't fully understand that. Try asking in another way."

# Send Message Function
def send_message():
    user_message = user_input.get().lower().strip()

    if user_message == "":
        return

    chat_area.config(state=tk.NORMAL)
    chat_area.insert(tk.END, f"You: {user_message}\n")

    bot_response = smart_match(user_message)

    chat_area.insert(tk.END, f"Bot: {bot_response}\n\n")
    chat_area.config(state=tk.DISABLED)

    chat_area.yview(tk.END)
    user_input.delete(0, tk.END)

# Main Window
root = tk.Tk()
root.title("AI ChatBot")
root.geometry("500x600")
root.configure(bg="#1e1e1e")

# Title
title = tk.Label(
    root,
    text="AI ChatBot ",
    font=("Arial", 20, "bold"),
    bg="#1e1e1e",
    fg="white"
)
title.pack(pady=10)

# Chat Area
chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    font=("Arial", 12),
    bg="#2b2b2b",
    fg="white",
    insertbackground="white"
)
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
chat_area.config(state=tk.DISABLED)

# Welcome Message
chat_area.config(state=tk.NORMAL)
chat_area.insert(tk.END, "Bot: Hello! Ask me anything \n\n")
chat_area.config(state=tk.DISABLED)

# Input Frame
input_frame = tk.Frame(root, bg="#1e1e1e")
input_frame.pack(pady=10)

user_input = tk.Entry(
    input_frame,
    width=30,
    font=("Arial", 14),
    bg="#2b2b2b",
    fg="white",
    insertbackground="white"
)
user_input.grid(row=0, column=0, padx=10)

user_input.bind("<Return>", lambda event: send_message())

send_button = tk.Button(
    input_frame,
    text="Send",
    command=send_message,
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    padx=10
)
send_button.grid(row=0, column=1)

root.mainloop()