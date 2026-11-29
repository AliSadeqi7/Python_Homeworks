
import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Keyboard-Controlled Player")
root.geometry("600x500")

# Canvas settings
canvas_width = 500
canvas_height = 350

canvas = tk.Canvas(
    root,
    width=canvas_width,
    height=canvas_height,
    bg="white"
)
canvas.pack(pady=10)

# Player settings
player_size = 30
x = 250
y = 175
speed = 10

# Create player
player = canvas.create_oval(
    x - player_size // 2,
    y - player_size // 2,
    x + player_size // 2,
    y + player_size // 2,
    fill="blue"
)

# Display coordinates
coordinate_label = tk.Label(root, text="")
coordinate_label.pack()


def update_coordinates():
    position = canvas.coords(player)
    center_x = (position[0] + position[2]) / 2
    center_y = (position[1] + position[3]) / 2

    coordinate_label.config(
        text=f"X: {center_x:.0f}, Y: {center_y:.0f}"
    )


# Move player
def move_player(event):
    step = speed

    # Move faster while Shift is pressed
    if event.state & 0x0001:
        step = speed * 2

    dx = 0
    dy = 0

    if event.keysym == "Up":
        dy = -step
    elif event.keysym == "Down":
        dy = step
    elif event.keysym == "Left":
        dx = -step
    elif event.keysym == "Right":
        dx = step

    # Current player position
    position = canvas.coords(player)

    # Check Canvas boundaries
    if position[0] + dx < 0:
        dx = -position[0]
    if position[1] + dy < 0:
        dy = -position[1]
    if position[2] + dx > canvas_width:
        dx = canvas_width - position[2]
    if position[3] + dy > canvas_height:
        dy = canvas_height - position[3]

    # Move player
    canvas.move(player, dx, dy)

    update_coordinates()


# Reset player using R key
def reset_player(event=None):
    canvas.coords(
        player,
        250 - player_size // 2,
        175 - player_size // 2,
        250 + player_size // 2,
        175 + player_size // 2
    )
    update_coordinates()


# Keyboard bindings
root.bind("<Up>", move_player)
root.bind("<Down>", move_player)
root.bind("<Left>", move_player)
root.bind("<Right>", move_player)
root.bind("<r>", reset_player)
root.bind("<R>", reset_player)

# Initial coordinates
update_coordinates()

# Keep keyboard focus on the window
root.focus_set()

root.mainloop()
