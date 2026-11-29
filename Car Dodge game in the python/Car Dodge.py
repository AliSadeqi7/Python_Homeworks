
import tkinter as tk
import random

WIDTH = 500
HEIGHT = 600

CAR_WIDTH = 45
CAR_HEIGHT = 75

PLAYER_SPEED = 25
ENEMY_SPEED = 5

score = 0
game_over = False
enemies = []
player_x = 225
player_y = 490



root = tk.Tk()
root.title("Car Dodge Game")
root.geometry("500x650")
root.resizable(False, False)

title = tk.Label(
    root,
    text="CAR DODGE GAME",
    font=("Arial", 20, "bold"),
    fg="blue"
)
title.pack(pady=5)

score_label = tk.Label(
    root,
    text="Score: 0",
    font=("Arial", 15, "bold")
)
score_label.pack()

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="gray"
)
canvas.pack()


canvas.create_rectangle(
    50, 0, 450, HEIGHT,
    fill="#333333"
)

# Road boundaries
canvas.create_line(
    50, 0, 50, HEIGHT,
    fill="white", width=4
)

canvas.create_line(
    450, 0, 450, HEIGHT,
    fill="white", width=4
)

# Road middle lines
for y in range(0, HEIGHT, 100):
    canvas.create_line(
        250, y, 250, y + 50,
        fill="white", width=4,
        tags="road_line"
    )


def create_player():

    global player

    player = canvas.create_rectangle(
        player_x,
        player_y,
        player_x + CAR_WIDTH,
        player_y + CAR_HEIGHT,
        fill="blue",
        outline="white",
        width=2
    )


def create_enemy():

    if game_over:
        return

    x = random.choice([100, 200, 300, 400])

    enemy = canvas.create_rectangle(
        x - CAR_WIDTH // 2,
        -CAR_HEIGHT,
        x + CAR_WIDTH // 2,
        0,
        fill="red",
        outline="white",
        width=2
    )

    enemies.append(enemy)


def move_left(event=None):

    if not game_over:

        x1, y1, x2, y2 = canvas.coords(player)

        if x1 > 55:
            canvas.move(player, -PLAYER_SPEED, 0)


def move_right(event=None):

    if not game_over:

        x1, y1, x2, y2 = canvas.coords(player)

        if x2 < 445:
            canvas.move(player, PLAYER_SPEED, 0)


def check_collision(enemy):

    px1, py1, px2, py2 = canvas.coords(player)
    ex1, ey1, ex2, ey2 = canvas.coords(enemy)

    if px1 < ex2 and px2 > ex1 and py1 < ey2 and py2 > ey1:
        return True

    return False


def end_game():

    global game_over

    game_over = True

    canvas.create_text(
        WIDTH // 2,
        HEIGHT // 2,
        text="GAME OVER",
        fill="yellow",
        font=("Arial", 35, "bold"),
        tags="game_over"
    )

    restart_button.pack(pady=5)


def update_score():

    global score

    score += 1

    score_label.config(text=f"Score: {score}")


def game_loop():

    global game_over, ENEMY_SPEED

    if game_over:
        return

    # Move road lines
    canvas.move("road_line", 0, 5)

    for line in canvas.find_withtag("road_line"):
        x1, y1, x2, y2 = canvas.coords(line)

        if y1 > HEIGHT:
            canvas.move(line, 0, -600)

    # Move enemies
    for enemy in enemies[:]:

        canvas.move(enemy, 0, ENEMY_SPEED)

        if check_collision(enemy):
            end_game()
            return

        x1, y1, x2, y2 = canvas.coords(enemy)

        if y1 > HEIGHT:

            canvas.delete(enemy)
            enemies.remove(enemy)

            update_score()

            if score % 5 == 0:
                ENEMY_SPEED += 1

    root.after(30, game_loop)


def enemy_spawner():

    if not game_over:

        create_enemy()

        root.after(1200, enemy_spawner)


def restart_game():

    global score, game_over, ENEMY_SPEED, enemies

    score = 0
    game_over = False
    ENEMY_SPEED = 5
    enemies = []

    canvas.delete("all")

    score_label.config(text="Score: 0")

    restart_button.pack_forget()

    # Rebuild road
    draw_road()

    # Create player
    create_player()

    # Start game loops
    game_loop()
    enemy_spawner()

def draw_road():

    canvas.create_rectangle(
        50, 0, 450, HEIGHT,
        fill="#333333"
    )

    canvas.create_line(
        50, 0, 50, HEIGHT,
        fill="white", width=4
    )

    canvas.create_line(
        450, 0, 450, HEIGHT,
        fill="white", width=4
    )

    for y in range(0, HEIGHT, 100):

        canvas.create_line(
            250, y, 250, y + 50,
            fill="white",
            width=4,
            tags="road_line"
        )


restart_button = tk.Button(
    root,
    text="RESTART GAME",
    font=("Arial", 12, "bold"),
    command=restart_game,
    bg="green",
    fg="white"
)


root.bind("<Left>", move_left)
root.bind("<Right>", move_right)

root.bind("a", move_left)
root.bind("d", move_right)


create_player()

game_loop()
enemy_spawner()

root.mainloop()
