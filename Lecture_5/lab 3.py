
import tkinter as tk

root = tk.Tk()
root.title("Responsive Layout")
root.geometry("600x400")
root.minsize(400, 300)

header = tk.Frame(root, bg="navy", height=60)
header.pack(fill="x")

header_label = tk.Label(
    header,
    text="Student Management System",
    font=("Arial", 18, "bold"),
    bg="navy",
    fg="white"
)
header_label.pack(pady=15)

content = tk.Frame(root, bg="white")
content.pack(fill="both", expand=True, padx=20, pady=20)

# Configure grid column
content.columnconfigure(1, weight=1)


tk.Label(content, text="Student Name:").grid(
    row=0, column=0, padx=10, pady=15, sticky="w"
)

tk.Label(content, text="Student ID:").grid(
    row=1, column=0, padx=10, pady=15, sticky="w"
)


name_entry = tk.Entry(content)
name_entry.grid(
    row=0, column=1, padx=10, pady=15, sticky="ew"
)

id_entry = tk.Entry(content)
id_entry.grid(
    row=1, column=1, padx=10, pady=15, sticky="ew"
)


footer = tk.Frame(root, bg="gray")
footer.pack(fill="x")

footer_label = tk.Label(
    footer,
    text="Advanced Programming Lab",
    bg="gray",
    fg="white"
)
footer_label.pack(pady=12)

root.mainloop()
