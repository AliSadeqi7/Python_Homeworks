
import tkinter as tk
from tkinter import messagebox


# 1. Create main window
root = tk.Tk()
root.title("Image Profile Card")
root.geometry("400x500")
root.resizable(False, False)


# 2. Create Profile Card Frame
profile_frame = tk.Frame(
    root,
    bg="white",
    bd=2,
    relief="groove"
)

profile_frame.pack(
    padx=30,
    pady=30,
    fill="both",
    expand=True
)


# 3. Load PNG Image
profile_image = tk.PhotoImage(file="profile.png")

# 4. Display Image
image_label = tk.Label(
    profile_frame,
    image=profile_image,
    bg="white"
)

image_label.pack(pady=15)


# 5. Display Name
name_label = tk.Label(
    profile_frame,
    text="Student Name",
    font=("Arial", 18, "bold"),
    bg="white"
)

name_label.pack(pady=5)


# 6. Display Department
department_label = tk.Label(
    profile_frame,
    text="Department: Information Systems",
    font=("Arial", 11),
    bg="white"
)

department_label.pack(pady=5)


# 7. Display Email
email_label = tk.Label(
    profile_frame,
    text="Email: student@example.com",
    font=("Arial", 10),
    bg="white"
)

email_label.pack(pady=5)


# 8. Edit Function
def edit_profile():

    messagebox.showinfo(
        "Edit Profile",
        "Edit button clicked!"
    )


# 9. Create Button Frame
button_frame = tk.Frame(
    profile_frame,
    bg="white"
)

button_frame.pack(pady=20)


# 10. Edit Button
edit_button = tk.Button(
    button_frame,
    text="Edit",
    font=("Arial", 11, "bold"),
    width=10,
    command=edit_profile
)

edit_button.pack(side="left", padx=10)


# 11. Close Button
close_button = tk.Button(
    button_frame,
    text="Close",
    font=("Arial", 11, "bold"),
    width=10,
    command=root.destroy
)

close_button.pack(side="left", padx=10)


# 12. Run Application
root.mainloop()
