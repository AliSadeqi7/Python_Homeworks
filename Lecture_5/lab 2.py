
import tkinter as tk

root = tk.Tk()
root.title("Student Registration Form")
root.geometry("450x350")
root.minsize(400, 300)

heading = tk.Label(
    root,
    text="Student Registration Form",
    font=("Arial", 18, "bold")
)
heading.grid(row=0, column=0, columnspan=2, pady=20)



tk.Label(root, text="Student ID:").grid(
    row=1, column=0, padx=10, pady=10, sticky="w"
)

tk.Label(root, text="Name:").grid(
    row=2, column=0, padx=10, pady=10, sticky="w"
)

tk.Label(root, text="Department:").grid(
    row=3, column=0, padx=10, pady=10, sticky="w"
)

tk.Label(root, text="Semester:").grid(
    row=4, column=0, padx=10, pady=10, sticky="w"
)

student_id_entry = tk.Entry(root)
student_id_entry.grid(row=1, column=1, padx=10, pady=10)

name_entry = tk.Entry(root)
name_entry.grid(row=2, column=1, padx=10, pady=10)

department_entry = tk.Entry(root)
department_entry.grid(row=3, column=1, padx=10, pady=10)

semester_entry = tk.Entry(root)
semester_entry.grid(row=4, column=1, padx=10, pady=10)

def save_data():

    student_id = student_id_entry.get()
    name = name_entry.get()
    department = department_entry.get()
    semester = semester_entry.get()

    print("===== Student Information =====")
    print("Student ID:", student_id)
    print("Name:", name)
    print("Department:", department)
    print("Semester:", semester)


def clear_data():

    student_id_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    department_entry.delete(0, tk.END)
    semester_entry.delete(0, tk.END)


save_button = tk.Button(
    root,
    text="Save",
    width=12,
    command=save_data
)
save_button.grid(row=5, column=0, padx=10, pady=20)

clear_button = tk.Button(
    root,
    text="Clear",
    width=12,
    command=clear_data
)
clear_button.grid(row=5, column=1, padx=10, pady=20)

root.mainloop()
