
import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Mouse Drawing Pad")
root.geometry("700x550")

# Brush size variable
brush_size = 5

# Display mouse coordinates
coordinate_label = tk.Label(root, text="Mouse Coordinates: X=0, Y=0")
coordinate_label.pack(pady=5)

# Create Canvas
canvas = tk.Canvas(root, width=650, height=400, bg="white")
canvas.pack(pady=10)


# Draw with the mouse
def draw(event):
    x = event.x
    y = event.y

    size = brush_size

    canvas.create_oval(
        x - size, y - size,
        x + size, y + size,
        fill="black",
        outline="black"
    )


# Show mouse coordinates
def show_coordinates(event):
    coordinate_label.config(
        text=f"Mouse Coordinates: X={event.x}, Y={event.y}"
    )


# Clear all drawings
def clear_canvas():
    canvas.delete("all")


# Erase nearby marks with right mouse button
def erase(event):
    x = event.x
    y = event.y

    items = canvas.find_overlapping(
        x - 15, y - 15,
        x + 15, y + 15
    )

    for item in items:
        canvas.delete(item)


# Bind mouse events
canvas.bind("<B1-Motion>", draw)
canvas.bind("<Motion>", show_coordinates)
canvas.bind("<B3-Motion>", erase)

# Clear button
clear_button = tk.Button(
    root,
    text="Clear Canvas",
    command=clear_canvas
)
clear_button.pack(pady=5)

root.mainloop()
