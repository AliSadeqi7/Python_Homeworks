
import tkinter as tk
from tkinter import ttk

# Main Window
root = tk.Tk()
root.title("Settings Panel")
root.geometry("550x650")
root.configure(bg="#eeeeee")

# Variables
email_var = tk.BooleanVar(value=True)
sms_var = tk.BooleanVar(value=False)
desktop_var = tk.BooleanVar(value=True)

theme_var = tk.StringVar(value="Light")
volume_var = tk.IntVar(value=50)
language_var = tk.StringVar(value="English")


# Title
title = tk.Label(
    root,
    text="Application Settings",
    font=("Arial", 20, "bold"),
    bg="#eeeeee"
)
title.pack(pady=15)


# Main Frame
main_frame = tk.Frame(root, bg="white", padx=25, pady=20)
main_frame.pack(padx=20, pady=10, fill="both", expand=True)


# 1. Notification Settings
tk.Label(
    main_frame,
    text="Notifications",
    font=("Arial", 14, "bold"),
    bg="white"
).pack(anchor="w", pady=8)

tk.Checkbutton(
    main_frame,
    text="Email Notifications",
    variable=email_var,
    bg="white"
).pack(anchor="w")

tk.Checkbutton(
    main_frame,
    text="SMS Notifications",
    variable=sms_var,
    bg="white"
).pack(anchor="w")

tk.Checkbutton(
    main_frame,
    text="Desktop Notifications",
    variable=desktop_var,
    bg="white"
).pack(anchor="w")


# 2. Theme Settings
tk.Label(
    main_frame,
    text="Select Theme",
    font=("Arial", 14, "bold"),
    bg="white"
).pack(anchor="w", pady=10)

tk.Radiobutton(
    main_frame,
    text="Light",
    variable=theme_var,
    value="Light",
    bg="white"
).pack(anchor="w")

tk.Radiobutton(
    main_frame,
    text="Dark",
    variable=theme_var,
    value="Dark",
    bg="white"
).pack(anchor="w")

tk.Radiobutton(
    main_frame,
    text="System",
    variable=theme_var,
    value="System",
    bg="white"
).pack(anchor="w")


# 3. Notification Volume
tk.Label(
    main_frame,
    text="Notification Volume",
    font=("Arial", 14, "bold"),
    bg="white"
).pack(anchor="w", pady=10)

volume_scale = tk.Scale(
    main_frame,
    from_=0,
    to=100,
    orient="horizontal",
    variable=volume_var,
    length=300
)
volume_scale.pack(anchor="w")


# 4. Language Settings
tk.Label(
    main_frame,
    text="Select Language",
    font=("Arial", 14, "bold"),
    bg="white"
).pack(anchor="w", pady=10)

language_combo = ttk.Combobox(
    main_frame,
    textvariable=language_var,
    values=["English", "Dari", "Pashto", "French"],
    state="readonly",
    width=25
)
language_combo.pack(anchor="w")


# 5. Summary Area
tk.Label(
    main_frame,
    text="Settings Summary",
    font=("Arial", 14, "bold"),
    bg="white"
).pack(anchor="w", pady=10)

summary_label = tk.Label(
    main_frame,
    text="Your settings will appear here.",
    bg="#eeeeee",
    justify="left",
    anchor="w",
    width=45,
    height=7
)
summary_label.pack(pady=5)


# Save Function
def save_settings():

    notifications = []

    if email_var.get():
        notifications.append("Email")

    if sms_var.get():
        notifications.append("SMS")

    if desktop_var.get():
        notifications.append("Desktop")

    if not notifications:
        notifications_text = "None"
    else:
        notifications_text = ", ".join(notifications)

    summary = (
        f"Notifications: {notifications_text}\n"
        f"Theme: {theme_var.get()}\n"
        f"Volume: {volume_var.get()}%\n"
        f"Language: {language_var.get()}"
    )

    summary_label.config(text=summary)


# Reset Function
def reset_settings():

    email_var.set(True)
    sms_var.set(False)
    desktop_var.set(True)

    theme_var.set("Light")
    volume_var.set(50)
    language_var.set("English")

    summary_label.config(
        text="Settings have been reset."
    )


# Buttons
button_frame = tk.Frame(main_frame, bg="white")
button_frame.pack(pady=15)

tk.Button(
    button_frame,
    text="Save Settings",
    command=save_settings,
    width=15,
    bg="lightgreen"
).grid(row=0, column=0, padx=10)

tk.Button(
    button_frame,
    text="Reset",
    command=reset_settings,
    width=15,
    bg="lightcoral"
).grid(row=0, column=1, padx=10)


# Run Application
root.mainloop()
