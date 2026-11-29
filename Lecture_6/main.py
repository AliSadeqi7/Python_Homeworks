
import tkinter as tk

root = tk.Tk()
root.title("Student Profile Form")
root.geometry("600x550")
root.minsize(450, 450)

header_frame = tk.Frame(root, bg="navy")
header_frame.pack(fill="x")

heading = tk.Label(
    header_frame,
    text="Student Profile Form",
    font=("Arial", 20, "bold"),
    bg="navy",
    fg="white"
)
heading.pack(pady=20)

form_frame = tk.Frame(root)
form_frame.pack(fill="both", expand=True, padx=30, pady=20)

form_frame.columnconfigure(1, weight=1)

tk.Label(form_frame, text="Full Name:").grid(
    row=0, column=0, padx=10, pady=10, sticky="w"
)

tk.Label(form_frame, text="Student ID:").grid(
    row=1, column=0, padx=10, pady=10, sticky="w"
)

tk.Label(form_frame, text="Email:").grid(
    row=2, column=0, padx=10, pady=10, sticky="w"
)

tk.Label(form_frame, text="Phone:").grid(
    row=3, column=0, padx=10, pady=10, sticky="w"
)

tk.Label(form_frame, text="Address:").grid(
    row=4, column=0, padx=10, pady=10, sticky="nw"
)

name_entry = tk.Entry(form_frame)
name_entry.grid(row=0, column=1, padx=10, pady=10, sticky="ew")

student_id_entry = tk.Entry(form_frame)
student_id_entry.grid(row=1, column=1, padx=10, pady=10, sticky="ew")

email_entry = tk.Entry(form_frame)
email_entry.grid(row=2, column=1, padx=10, pady=10, sticky="ew")

phone_entry = tk.Entry(form_frame)
phone_entry.grid(row=3, column=1, padx=10, pady=10, sticky="ew")


# 6. Multi-line Address Text widget
address_text = tk.Text(
    form_frame,
    height=4,
    width=30
)

address_text.grid(
    row=4,
    column=1,
    padx=10,
    pady=10,
    sticky="ew"
)


# 7. Actions Frame
actions_frame = tk.Frame(root)
actions_frame.pack(pady=10)


# 8. Status Label
status_label = tk.Label(
    root,
    text="Ready",
    fg="blue",
    font=("Arial", 11)
)
status_label.pack(pady=10)


# 9. Save Function
def save_profile():

    full_name = name_entry.get()
    student_id = student_id_entry.get()
    email = email_entry.get()
    phone = phone_entry.get()
    address = address_text.get("1.0", tk.END).strip()

    print("\n===== Student Profile =====")
    print("Full Name:", full_name)
    print("Student ID:", student_id)
    print("Email:", email)
    print("Phone:", phone)
    print("Address:", address)

    status_label.config(
        text="Profile saved successfully!",
        fg="green"
    )


# 10. Clear Function
def clear_profile():

    name_entry.delete(0, tk.END)
    student_id_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)

    address_text.delete("1.0", tk.END)

    status_label.config(
        text="All fields cleared!",
        fg="red"
    )


# 11. Create Buttons
save_button = tk.Button(
    actions_frame,
    text="Save",
    width=12,
    command=save_profile
)
save_button.pack(side="left", padx=10)

clear_button = tk.Button(
    actions_frame,
    text="Clear",
    width=12,
    command=clear_profile
)
clear_button.pack(side="left", padx=10)


# 12. Run application
root.mainloop()
