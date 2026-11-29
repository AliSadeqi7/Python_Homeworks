
import tkinter as tk

root = tk.Tk()
root.title("Mouse Event Tracker")
root.geometry("600x450")

double_clicks = 0

title = tk.Label(
    root,
    text="Mouse Event Tracker",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

coordinate_label = tk.Label(
    root,
    text="X: 0   Y: 0",
    font=("Arial", 12)
)
coordinate_label.pack(pady=5)

feedback_label = tk.Label(
    root,
    text="Move your mouse inside the Frame",
    font=("Arial", 12),
    fg="blue"
)
feedback_label.pack(pady=5)

counter_label = tk.Label(
    root,
    text="Double Clicks: 0",
    font=("Arial", 12)
)
counter_label.pack(pady=5)

frame = tk.Frame(
    root,
    bg="lightgray",
    width=500,
    height=250,
    relief="solid",
    borderwidth=2
)
frame.pack(pady=15)

frame.pack_propagate(False)

def mouse_motion(event):
    coordinate_label.config(
        text=f"X: {event.x}   Y: {event.y}"
    )


#
def left_click(event):
    feedback_label.config(text="Left Click!")


def double_click(event):
    global double_clicks
    double_clicks += 1

    counter_label.config(
        text=f"Double Clicks: {double_clicks}"
    )


def mouse_enter(event):
    feedback_label.config(text="Mouse Entered the Frame")


# Mouse leave function
def mouse_leave(event):
    feedback_label.config(text="Mouse Left the Frame")


# Bind mouse events
frame.bind("<Motion>", mouse_motion)
frame.bind("<Button-1>", left_click)
frame.bind("<Double-Button-1>", double_click)
frame.bind("<Enter>", mouse_enter)
frame.bind("<Leave>", mouse_leave)

# Run application
root.mainloop()
