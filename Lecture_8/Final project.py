
import tkinter as tk

# ---------------- Main Window ----------------
root = tk.Tk()
root.title("Interactive Animation")
root.geometry("750x650")

# ---------------- Variables ----------------
canvas_width = 700
canvas_height = 430

player_size = 25
player_speed = 10

ball_dx = 4
ball_dy = 3

running = False
after_id = None

last_mouse_x = None
last_mouse_y = None

# ---------------- Canvas Frame ----------------
canvas_frame = tk.Frame(root)
canvas_frame.pack(pady=10)

canvas = tk.Canvas(
    canvas_frame,
    width=canvas_width,
    height=canvas_height,
    bg="white"
)
canvas.pack()

# ---------------- Player ----------------
player = canvas.create_rectangle(
    50, 50, 50 + player_size, 50 + player_size,
    fill="blue"
)

# ---------------- Automatic Ball ----------------
ball = canvas.create_oval(
    200, 100, 230, 130,
    fill="red"
)

# ---------------- Target ----------------
target = None

# ---------------- Status Frame ----------------
status_frame = tk.Frame(root)
status_frame.pack(pady=5)

status_label = tk.Label(
    status_frame,
    text="Status: Paused",
    width=20
)
status_label.pack(side="left", padx=5)

coordinates_label = tk.Label(
    status_frame,
    text="Player X: 62, Y: 62",
    width=22
)
coordinates_label.pack(side="left", padx=5)

speed_label = tk.Label(
    status_frame,
    text="Speed: 10",
    width=12
)
speed_label.pack(side="left", padx=5)


# ---------------- Update Status ----------------
def update_status():
    position = canvas.coords(player)

    center_x = (position[0] + position[2]) / 2
    center_y = (position[1] + position[3]) / 2

    coordinates_label.config(
        text=f"Player X: {center_x:.0f}, Y: {center_y:.0f}"
    )

    speed_label.config(
        text=f"Speed: {player_speed}"
    )


# ---------------- Move Player ----------------
def move_player(event):
    position = canvas.coords(player)

    dx = 0
    dy = 0

    if event.keysym == "Up":
        dy = -player_speed
    elif event.keysym == "Down":
        dy = player_speed
    elif event.keysym == "Left":
        dx = -player_speed
    elif event.keysym == "Right":
        dx = player_speed

    # Prevent player from leaving Canvas
    if position[0] + dx < 0:
        dx = -position[0]
    if position[2] + dx > canvas_width:
        dx = canvas_width - position[2]
    if position[1] + dy < 0:
        dy = -position[1]
    if position[3] + dy > canvas_height:
        dy = canvas_height - position[3]

    canvas.move(player, dx, dy)
    update_status()


# ---------------- Set Target with Mouse ----------------
def set_target(event):
    global target

    if target is not None:
        canvas.delete(target)

    size = 12

    target = canvas.create_oval(
        event.x - size,
        event.y - size,
        event.x + size,
        event.y + size,
        fill="green",
        outline="darkgreen"
    )

    status_label.config(text="Status: Target Set")


# ---------------- Draw with Mouse Drag ----------------
def start_drawing(event):
    global last_mouse_x, last_mouse_y

    last_mouse_x = event.x
    last_mouse_y = event.y


def draw_with_mouse(event):
    global last_mouse_x, last_mouse_y

    if last_mouse_x is not None:
        canvas.create_line(
            last_mouse_x,
            last_mouse_y,
            event.x,
            event.y,
            fill="black",
            width=3
        )

    last_mouse_x = event.x
    last_mouse_y = event.y


def stop_drawing(event):
    global last_mouse_x, last_mouse_y

    last_mouse_x = None
    last_mouse_y = None


# ---------------- Automatic Animation ----------------
def animate():
    global ball_dx, ball_dy, after_id

    if not running:
        return

    canvas.move(ball, ball_dx, ball_dy)

    position = canvas.coords(ball)

    # Horizontal boundary detection
    if position[0] <= 0:
        ball_dx = abs(ball_dx)
    elif position[2] >= canvas_width:
        ball_dx = -abs(ball_dx)

    # Vertical boundary detection
    if position[1] <= 0:
        ball_dy = abs(ball_dy)
    elif position[3] >= canvas_height:
        ball_dy = -abs(ball_dy)

    after_id = root.after(20, animate)


# ---------------- Start ----------------
def start_animation():
    global running

    if not running:
        running = True
        status_label.config(text="Status: Running")
        animate()


# ---------------- Pause ----------------
def pause_animation():
    global running, after_id

    running = False

    if after_id is not None:
        root.after_cancel(after_id)
        after_id = None

    status_label.config(text="Status: Paused")


# ---------------- Reset ----------------
def reset_animation():
    global ball_dx, ball_dy, target

    pause_animation()

    # Reset player
    canvas.coords(
        player, 50, 50,
        50 + player_size, 50 + player_size
    )

    # Reset ball
    canvas.coords(ball, 200, 100, 230, 130)
    ball_dx = 4
    ball_dy = 3

    # Remove target
    if target is not None:
        canvas.delete(target)
        target = None

    # Remove mouse drawings
    canvas.delete("all")

    # Recreate player and ball
    canvas.coords(
        player, 50, 50,
        50 + player_size, 50 + player_size
    )
    canvas.coords(ball, 200, 100, 230, 130)

    update_status()
    status_label.config(text="Status: Reset")


# ---------------- Controls Frame ----------------
controls_frame = tk.Frame(root)
controls_frame.pack(pady=10)

tk.Button(
    controls_frame,
    text="Start",
    width=10,
    command=start_animation
).pack(side="left", padx=5)

tk.Button(
    controls_frame,
    text="Pause",
    width=10,
    command=pause_animation
).pack(side="left", padx=5)

tk.Button(
    controls_frame,
    text="Reset",
    width=10,
    command=reset_animation
).pack(side="left", padx=5)


# ---------------- Event Bindings ----------------
root.bind("<Up>", move_player)
root.bind("<Down>", move_player)
root.bind("<Left>", move_player)
root.bind("<Right>", move_player)

canvas.bind("<Button-1>", set_target)
canvas.bind("<Button-1>", start_drawing, add="+")
canvas.bind("<B1-Motion>", draw_with_mouse)
canvas.bind("<ButtonRelease-1>", stop_drawing)

root.focus_set()
update_status()

root.mainloop()
