import tkinter as tk
from tkinter import ttk

def click():
    entry_get = entry.get()
    print(entry_get)
    final_label.config(text=entry_get)
    entry2.config("button pressed!")




root = tk.Tk()
root.title("Con you help me")
root.geometry("300x300")
root.configure(background="black")

label = ttk.Label(root, text="type something",background="green",foreground="white")
label.pack(pady=20)

string_var = tk.StringVar()

entry = ttk.Entry(root,background="black",foreground="black",textvariable=string_var)
entry.pack(pady=20)

entry2 = ttk.Entry(root,background="black",foreground="black",textvariable=string_var)
entry2.pack(pady=20)

back = ttk.Button(root,text="click",command=click)
back.pack()
# In here I want to create Tkinter variable.

final_label= ttk.Label(root,text="",background="black",foreground="white",textvariable=string_var)
final_label.pack(pady=20)








root.mainloop()