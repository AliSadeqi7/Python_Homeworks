
import tkinter as tk
from tkinter import messagebox


# 1. Create main window
root = tk.Tk()
root.title("Simple Notes Editor")
root.geometry("650x500")
root.minsize(450, 350)


# 2. Header Frame
header_frame = tk.Frame(root, bg="navy")
header_frame.pack(fill="x")

heading = tk.Label(
    header_frame,
    text="My Notes Editor",
    font=("Arial", 20, "bold"),
    bg="navy",
    fg="white"
)
heading.pack(pady=15)


# 3. Editor Frame
editor_frame = tk.Frame(root)
editor_frame.pack(fill="both", expand=True, padx=15, pady=15)

# Make Text widget expand
editor_frame.rowconfigure(0, weight=1)
editor_frame.columnconfigure(0, weight=1)


# 4. Create Text widget
notes_text = tk.Text(
    editor_frame,
    font=("Arial", 12),
    wrap="word"
)

notes_text.grid(
    row=0,
    column=0,
    sticky="nsew"
)


# 5. Status Label
status_label = tk.Label(
    root,
    text="Ready",
    fg="blue",
    font=("Arial", 10)
)
status_label.pack(pady=5)


# 6. Action Frame
action_frame = tk.Frame(root)
action_frame.pack(pady=10)


# 7. Clear Function
def clear_notes():

    notes_text.delete("1.0", tk.END)

    status_label.config(
        text="Notes cleared!",
        fg="red"
    )


# 8. Insert Sample Text Function
def insert_sample():

    sample = """Welcome to My Notes Editor!

This is a sample note.

You can write your own notes here.
You can clear, save and load your notes."""

    notes_text.delete("1.0", tk.END)
    notes_text.insert(tk.END, sample)

    status_label.config(
        text="Sample text inserted!",
        fg="green"
    )


# 9. Disable Function
def disable_editor():

    notes_text.config(state="disabled")

    status_label.config(
        text="Editor disabled!",
        fg="red"
    )


# 10. Enable Function
def enable_editor():

    notes_text.config(state="normal")

    status_label.config(
        text="Editor enabled!",
        fg="green"
    )


# 11. Save Notes Function
def save_notes():

    try:
        content = notes_text.get("1.0", tk.END)

        with open("my_notes.txt", "w", encoding="utf-8") as file:
            file.write(content)

    except OSError as error:
        messagebox.showerror("File Error", str(error))

    else:
        status_label.config(
            text="Notes saved successfully!",
            fg="green"
        )


# 12. Load Notes Function
def load_notes():

    try:
        with open("my_notes.txt", "r", encoding="utf-8") as file:
            content = file.read()

    except FileNotFoundError:
        messagebox.showerror(
            "File Error",
            "Notes file does not exist!"
        )

    except OSError as error:
        messagebox.showerror("File Error", str(error))

    else:
        notes_text.config(state="normal")
        notes_text.delete("1.0", tk.END)
        notes_text.insert(tk.END, content)

        status_label.config(
            text="Notes loaded successfully!",
            fg="green"
        )


# 13. Create Buttons
tk.Button(
    action_frame,
    text="Clear",
    width=10,
    command=clear_notes
).pack(side="left", padx=5)

tk.Button(
    action_frame,
    text="Sample Text",
    width=12,
    command=insert_sample
).pack(side="left", padx=5)

tk.Button(
    action_frame,
    text="Disable",
    width=10,
    command=disable_editor
).pack(side="left", padx=5)

tk.Button(
    action_frame,
    text="Enable",
    width=10,
    command=enable_editor
).pack(side="left", padx=5)

tk.Button(
    action_frame,
    text="Save",
    width=10,
    command=save_notes
).pack(side="left", padx=5)

tk.Button(
    action_frame,
    text="Load",
    width=10,
    command=load_notes
).pack(side="left", padx=5)


# 14. Run application
root.mainloop()
