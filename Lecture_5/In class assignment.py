
import tkinter as tk

# 1. Create main window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("350x450")
root.minsize(300, 400)

# 2. Create display Entry
display = tk.Entry(
    root,
    font=("Arial", 22),
    justify="right",
    bd=5
)

# Display spans multiple columns
display.grid(
    row=0,
    column=0,
    columnspan=4,
    padx=10,
    pady=15,
    sticky="nsew"
)

# 3. Calculator buttons
buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "C", "0", "=", "+",
]

# 4. Configure columns to expand evenly
for column in range(4):
    root.columnconfigure(column, weight=1)

# Configure rows to expand
for row in range(1, 5):
    root.rowconfigure(row, weight=1)

# 5. Create buttons using grid()
row = 1
column = 0

for button_text in buttons:

    button = tk.Button(
        root,
        text=button_text,
        font=("Arial", 18),
        width=5,
        height=2
    )

    button.grid(
        row=row,
        column=column,
        padx=5,
        pady=5,
        sticky="nsew"
    )

    column += 1

    if column == 4:
        column = 0
        row += 1

# 6. Run application
root.mainloop()
