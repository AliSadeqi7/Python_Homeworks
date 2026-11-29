
import tkinter as tk


root = tk.Tk()

root.title("Advanced Programming Lab")

root.geometry("500x400")

root.minsize(350, 300)

heading = tk.Label(
    root,
    text="Welcome to Advanced Programming Lab",
    font=("Arial", 16, "bold")
)

heading.pack(pady=20)


button1 = tk.Button(root, text="Button 1")
button1.pack(pady=5)

button2 = tk.Button(root, text="Button 2")
button2.pack(pady=5)

button3 = tk.Button(root, text="Button 3")
button3.pack(pady=5)

region = tk.Label(
    root,
    text="This region fills horizontally",
    bg="lightblue",
    padx=10,
    pady=10
)

region.pack(fill="x", padx=20, pady=20)

root.mainloop()
