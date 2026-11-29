import tkinter as tk
def pressed():
    print(string_var.get())


root = tk.Tk()
root.geometry("300x300")
root.title("New Window")

string_var = tk.StringVar(value="Hello World")

label = tk.Label(root, text="New Window",textvariable=string_var)
label.pack()

entry = tk.Entry(root, width=30,textvariable=string_var)
entry.pack()

button = tk.Button(root, text="Check",command=pressed)
button.pack()

label2 = tk.Label(root)
label2.pack()


root.mainloop()