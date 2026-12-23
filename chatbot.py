import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime
import random

# Conversation counter
message_count = 0

# Predefined responses
responses = {
    "hello": [
        "Hello! How can I help you?",
        "Hi! Nice to meet you!",
        "Hey! What would you like to know?"
    ],

    "how are you": [
        "I am doing well! Thank you.",
        "I am great! How can I help you?"
    ],

    "your name": [
        "My name is SmartBot.",
        "I am SmartBot, a rule-based chatbot."
    ],

    "artificial intelligence": [
        "AI helps machines perform intelligent tasks."
    ],

    "what is ai": [
        "AI stands for Artificial Intelligence."
    ],

    "python": [
        "Python is a popular programming language.",
        "Python is widely used in AI and data science."
    ],

    "machine learning": [
        "Machine learning helps computers learn from data."
    ],

    "thank you": [
        "You're welcome!",
        "Happy to help!"
    ]
}


# Function to generate chatbot response
def get_response(user_input):
    user_input = user_input.lower().strip()

    # Date
    if "date" in user_input:
        return datetime.now().strftime(
            "Today's date is %d-%m-%Y"
        )

    # Time
    elif "time" in user_input:
        return datetime.now().strftime(
            "Current time is %I:%M %p"
        )

    # Help menu
    elif user_input == "help":
        return (
            "You can ask me about:\n"
            "- Hello\n"
            "- Your name\n"
            "- How are you\n"
            "- AI\n"
            "- Python\n"
            "- Machine learning\n"
            "- Date and time\n"
            "- Bye"
        )

    # Exit command
    elif user_input in ["bye", "exit", "quit"]:
        return "Goodbye! Have a nice day!"

    # Keyword matching
    else:
        for keyword in responses:
            if keyword in user_input:
                return random.choice(responses[keyword])

        if user_input == "hi":
            return random.choice(responses["hello"])

        return "Sorry, I don't understand. Type 'help'."


# Function to send a message
def send_message(event=None):
    global message_count

    user_input = entry.get().strip()

    if user_input == "":
        return

    message_count += 1

    # Display user message
    chat_area.insert(tk.END, "You: " + user_input + "\n", "user")

    # Generate and display response
    bot_response = get_response(user_input)

    chat_area.insert(
        tk.END,
        "SmartBot: " + bot_response + "\n\n",
        "bot"
    )

    # Clear input box
    entry.delete(0, tk.END)

    # Scroll to latest message
    chat_area.see(tk.END)

    # Update message counter
    counter_label.config(
        text="Messages: " + str(message_count)
    )

    # Disable sending after exit command
    if user_input.lower() in ["bye", "exit", "quit"]:
        entry.config(state=tk.DISABLED)
        send_button.config(state=tk.DISABLED)


# Function to clear chat
def clear_chat():
    global message_count

    chat_area.delete("1.0", tk.END)
    message_count = 0

    chat_area.insert(
        tk.END,
        "SmartBot: Chat cleared. How can I help?\n\n",
        "bot"
    )

    counter_label.config(text="Messages: 0")
    entry.config(state=tk.NORMAL)
    send_button.config(state=tk.NORMAL)
    entry.focus()


# Create main window
window = tk.Tk()
window.title("SmartBot - Rule-Based Chatbot")
window.geometry("650x550")
window.configure(bg="#F0F4F8")

# Heading
heading = tk.Label(
    window,
    text="SmartBot AI",
    font=("Arial", 22, "bold"),
    bg="#1E3A8A",
    fg="white",
    pady=15
)
heading.pack(fill=tk.X)

# Subtitle
subtitle = tk.Label(
    window,
    text="Rule-Based Chatbot",
    font=("Arial", 12),
    bg="#F0F4F8",
    fg="#334155"
)
subtitle.pack(pady=5)

# Chat display area
chat_area = scrolledtext.ScrolledText(
    window,
    wrap=tk.WORD,
    font=("Arial", 12),
    bg="white",
    height=18
)
chat_area.pack(
    padx=15,
    pady=10,
    fill=tk.BOTH,
    expand=True
)

# Message colours
chat_area.tag_config("user", foreground="#1D4ED8")
chat_area.tag_config("bot", foreground="#15803D")

# Welcome message
chat_area.insert(
    tk.END,
    "SmartBot: Welcome! Type 'help' to see available commands.\n\n",
    "bot"
)

# Input frame
input_frame = tk.Frame(window, bg="#F0F4F8")
input_frame.pack(fill=tk.X, padx=15, pady=5)

# Input box
entry = tk.Entry(
    input_frame,
    font=("Arial", 13)
)
entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=7)

# Send button
send_button = tk.Button(
    input_frame,
    text="Send",
    font=("Arial", 12, "bold"),
    bg="#2563EB",
    fg="white",
    command=send_message
)
send_button.pack(side=tk.LEFT, padx=5)

# Enter key support
entry.bind("<Return>", send_message)

# Bottom frame
bottom_frame = tk.Frame(window, bg="#F0F4F8")
bottom_frame.pack(fill=tk.X, padx=15, pady=10)

# Clear button
clear_button = tk.Button(
    bottom_frame,
    text="Clear Chat",
    bg="#DC2626",
    fg="white",
    font=("Arial", 10),
    command=clear_chat
)
clear_button.pack(side=tk.LEFT)

# Message counter
counter_label = tk.Label(
    bottom_frame,
    text="Messages: 0",
    bg="#F0F4F8",
    font=("Arial", 11)
)
counter_label.pack(side=tk.RIGHT)

# Start application
entry.focus()
window.mainloop()