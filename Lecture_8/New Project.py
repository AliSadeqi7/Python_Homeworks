import tkinter as tk
import datetime as dt


def check():
    name = name_entry.get()
    password = pass_entry.get()

    if name == "Ali" and password == "123":
        f_label.config(text="Login Successful",fg="green")
    else:
        f_label.config(text="Incorrect Password Or Name",fg="red")

# 1. CREAT WINDOW AND ANOTHER NECESSARY COMPONENTS.
root = tk.Tk()
root.geometry("450x350")
root.title("Page Login")
root.configure(background="black")
label = tk.Label(root, text="New Project",bg="black",fg="green",font=("Times New Roman",30,"bold"))
label.grid(row=0,column=0,columnspan=2,padx=20,pady=10)

# 2. CREAT NAME_LABEL
name_label = tk.Label(root,bg="black",fg="green",text="Name",font=("Times New Roman",12,"bold"))
name_label.grid(row=1,column=1,columnspan=2)
name_entry = tk.Entry(root,bg="black",fg="white")
name_entry.grid(row=1,column=2,columnspan=2)

# 3. CREATE PASS_LABEL
pass_label = tk.Label(root,bg="black",fg="green",text="Password",font=("Times New Roman",12,"bold"))
pass_label.grid(row=2,column=1,columnspan=2)
pass_entry = tk.Entry(root,bg="black",fg="white",show="*")
pass_entry.grid(row=2,column=2,columnspan=2)

# 4. CREATE BUTTON AND ENDING_LABEL
button = tk.Button(root,bg="black",fg="green",text="Login",font=("Times New Roman",12,"bold"),command=check)
button.grid(row=3,column=3,columnspan=3)
root.bind_all("<Return>",lambda e: check()) #***********************************************************
f_label = tk.Label(root,bg="black",fg="green")
f_label.grid(row=4,column=2,columnspan=2)

# 5. CREATE MAINLOOP.
root.mainloop()
