
import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Bouncing Ball")
root.geometry("600x500")

# Canvas settings
canvas_width = 550
canvas_height = 350

canvas = tk.Canvas(
    root,
    width=canvas_width,
    height=canvas_height,
    bg="white"
)
canvas.pack(pady=10)

# Ball settings
ball_radius = 20
x = 100
y = 100
dx = 4
dy = 3

# Animation settings
running = False
after_id = None

# Create ball
ball = canvas.create_oval(
    x - ball_radius,
    y - ball_radius,
    x + ball_radius,
    y + ball_radius,
    fill="red"
)


# Move the ball
def animate():
    global dx, dy, running, after_id

    if not running:
        return

    canvas.move(ball, dx, dy)

    # Get current ball position
    x1, y1, x2, y2 = canvas.coords(ball)

    # Reverse horizontal direction
    if x1 <= 0:
        dx = abs(dx)
    elif x2 >= canvas_width:
        dx = -abs(dx)

    # Reverse vertical direction
    if y1 <= 0:
        dy = abs(dy)
    elif y2 >= canvas_height:
        dy = -abs(dy)

    # Schedule next animation frame
    after_id = root.after(20, animate)


# Start animation
def start():
    global running

    if not running:
        running = True
        animate()


# Pause animation
def pause():
    global running, after_id

    running = False

    if after_id is not None:
        root.after_cancel(after_id)
        after_id = None


# Reset ball
def reset():
    global dx, dy

    pause()

    canvas.coords(
        ball,
        100 - ball_radius,
        100 - ball_radius,
        100 + ball_radius,
        100 + ball_radius
    )

    dx = 4
    dy = 3


# Increase speed
def faster():
    global dx, dy

    if dx > 0:
        dx += 1
    else:
        dx -= 1

    if dy > 0:
        dy += 1
    else:
        dy -= 1


# Decrease speed
def slower():
    global dx, dy

    if abs(dx) > 1:
        dx = dx - 1 if dx > 0 else dx + 1

    if abs(dy) > 1:
        dy = dy - 1 if dy > 0 else dy + 1


# Create buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(
    button_frame, text="Start", command=start
).pack(side="left", padx=5)

tk.Button(
    button_frame, text="Pause", command=pause
).pack(side="left", padx=5)

tk.Button(
    button_frame, text="Reset", command=reset
).pack(side="left", padx=5)

tk.Button(
    button_frame, text="Faster", command=faster
).pack(side="left", padx=5)

tk.Button(
    button_frame, text="Slower", command=slower
).pack(side="left", padx=5)

root.mainloop()
