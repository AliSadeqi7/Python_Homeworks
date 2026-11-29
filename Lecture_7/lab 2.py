
import tkinter as tk

root = tk.Tk()
root.title("Keyboard Event Viewer")
root.geometry("600x400")

title = tk.Label(
    root,
    text="Keyboard Event Viewer",
    font=("Arial", 18, "bold")
)
title.pack(pady=15)

key_label = tk.Label(
    root,
    text="Last Key: None",
    font=("Arial", 14),
    fg="blue"
)
key_label.pack(pady=15)

status_label = tk.Label(
    root,
    text="Status: Waiting for keyboard input",
    font=("Arial", 12),
    fg="green"
)
status_label.pack(pady=10)

# Entry widget
entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=30
)
entry.pack(pady=20)

# Instructions
instruction = tk.Label(
    root,
    text="Press any key, ESC to clear, or Ctrl + S to save.",
    font=("Arial", 10)
)
instruction.pack(pady=10)


# Key press function
def key_pressed(event):
    key_label.config(
        text=f"Key: {event.keysym} | Character: {event.char}"
    )

    status_label.config(text="Status: Key Pressed")


# Escape function
def clear_display(event):
    key_label.config(text="Last Key: None")
    status_label.config(text="Status: Display Cleared")


# Ctrl + S function
def save_status(event):
    status_label.config(text="Status: Saved!")
    return "break"


# Bind events to root window
root.bind("<KeyPress>", key_pressed)
root.bind("<Escape>", clear_display)
root.bind("<Control-s>", save_status)
root.bind("<Control-S>", save_status)

# Run application
root.mainloop()
