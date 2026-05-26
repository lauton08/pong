import turtle
import time
import random

# ==========================
# Configuração da tela
# ==========================
window = turtle.Screen()
window.title("Pong Powers")
window.bgcolor("black")
window.setup(width=1200, height=600)
window.tracer(0)

# ==========================
# FPS
# ==========================
fps_pen = turtle.Turtle()
fps_pen.speed(0)
fps_pen.color("green")
fps_pen.penup()
fps_pen.hideturtle()
fps_pen.goto(-570, 260)

fps_tempo = time.time()
fps_contador = 0
fps_atual = 0

# ==========================
# Raquete A
# ==========================
paddle_a = turtle.Turtle()
paddle_a.speed(0)
paddle_a.shape("square")
paddle_a.color("white")
paddle_a.shapesize(stretch_wid=5, stretch_len=1)
paddle_a.penup()
paddle_a.goto(-540, 0)

# ==========================
# Raquete B
# ==========================
paddle_b = turtle.Turtle()
paddle_b.speed(0)
paddle_b.shape("square")
paddle_b.color("white")
paddle_b.shapesize(stretch_wid=5, stretch_len=1)
paddle_b.penup()
paddle_b.goto(540, 0)

# ==========================
# Bola
# ==========================
ball = turtle.Turtle()
ball.speed(0)
ball.shape("circle")
ball.color("pink")
ball.penup()
ball.goto(0, 0)

ball.dx = 5
ball.dy = 5

# ==========================
# Variáveis do jogo
# ==========================
score_a = 0
score_b = 0

paused = False
freeze_a = False
freeze_b = False

shield_a = False
shield_b = False

power_a = None
power_b = None

# ==========================
# Placar
# ==========================
pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)

pen.write(
    "SIGMA: 0  ALFA: 0",
    align="center",
    font=("Courier", 24, "normal")
)

# ==========================
# Texto de gol
# ==========================
goal_pen = turtle.Turtle()
goal_pen.speed(0)
goal_pen.color("yellow")
goal_pen.penup()
goal_pen.hideturtle()
goal_pen.goto(0, 0)

# ==========================
# Pause
# ==========================
pause_pen = turtle.Turtle()
pause_pen.speed(0)
pause_pen.color("red")
pause_pen.penup()
pause_pen.hideturtle()
pause_pen.goto(0, 0)

# ==========================
# Texto de poderes
# ==========================
power_pen = turtle.Turtle()
power_pen.speed(0)
power_pen.color("cyan")
power_pen.penup()
power_pen.hideturtle()
power_pen.goto(0, -50)

powers = [
    "gigante",
    "freeze",
    "turbo",
    "shield",
    "invisivel"
]

# ==========================
# Movimento contínuo
# ==========================
w_pressed = False
s_pressed = False
up_pressed = False
down_pressed = False


# -------- Jogador A --------
def w_down():
    global w_pressed
    w_pressed = True

def w_up():
    global w_pressed
    w_pressed = False


def s_down():
    global s_pressed
    s_pressed = True

def s_up():
    global s_pressed
    s_pressed = False


# -------- Jogador B --------
def up_down():
    global up_pressed
    up_pressed = True

def up_up():
    global up_pressed
    up_pressed = False


def down_down():
    global down_pressed
    down_pressed = True

def down_up():
    global down_pressed
    down_pressed = False

# ==========================
# Pause
# ==========================
def toggle_pause():
    global paused

    paused = not paused

    if paused:
        pause_pen.write(
            "PAUSADO",
            align="center",
            font=("Courier", 40, "bold")
        )
    else:
        pause_pen.clear()

# ==========================
# Reset poderes
# ==========================
def reset_gigante_a():
    paddle_a.shapesize(stretch_wid=5, stretch_len=1)

def reset_gigante_b():
    paddle_b.shapesize(stretch_wid=5, stretch_len=1)

def reset_freeze_a():
    global freeze_a
    freeze_a = False

def reset_freeze_b():
    global freeze_b
    freeze_b = False

def reset_turbo():
    ball.dx = 5 if ball.dx > 0 else -5
    ball.dy = 5 if ball.dy > 0 else -5

def reset_ball():
    ball.color("blue")

# ==========================
# Usar poder jogador A
# ==========================
def use_power_a():
    global power_a, freeze_b, shield_a

    if power_a is None:
        return

    if power_a == "gigante":
        paddle_a.shapesize(stretch_wid=8)
        window.ontimer(reset_gigante_a, 5000)

    elif power_a == "freeze":
        freeze_b = True
        window.ontimer(reset_freeze_b, 3000)

    elif power_a == "turbo":
        ball.dx *= 2
        ball.dy *= 2
        window.ontimer(reset_turbo, 5000)

    elif power_a == "shield":
        shield_a = True

    elif power_a == "invisivel":
        ball.color("black")
        window.ontimer(reset_ball, 3000)

    power_pen.clear()
    power_a = None

# ==========================
# Usar poder jogador B
# ==========================
def use_power_b():
    global power_b, freeze_a, shield_b

    if power_b is None:
        return

    if power_b == "gigante":
        paddle_b.shapesize(stretch_wid=8)
        window.ontimer(reset_gigante_b, 5000)

    elif power_b == "freeze":
        freeze_a = True
        window.ontimer(reset_freeze_a, 3000)

    elif power_b == "turbo":
        ball.dx *= 2
        ball.dy *= 2
        window.ontimer(reset_turbo, 5000)

    elif power_b == "shield":
        shield_b = True

    elif power_b == "invisivel":
        ball.color("black")
        window.ontimer(reset_ball, 3000)

    power_pen.clear()
    power_b = None

# ==========================
# Controles
# ==========================
window.listen()

# Jogador A
window.onkeypress(w_down, "w")
window.onkeyrelease(w_up, "w")

window.onkeypress(s_down, "s")
window.onkeyrelease(s_up, "s")

# Jogador B
window.onkeypress(up_down, "Up")
window.onkeyrelease(up_up, "Up")

window.onkeypress(down_down, "Down")
window.onkeyrelease(down_up, "Down")

window.onkeypress(toggle_pause, "p")

# Poderes
window.onkeypress(use_power_a, "e")
window.onkeypress(use_power_b, "Shift_R")
# ==========================
# Loop principal do jogo
# ==========================
while True:
    window.update()

    # ==========================
    # Movimento contínuo
    # ==========================
    if not paused:

        # Jogador A
        if w_pressed and not freeze_a:
            if paddle_a.ycor() < 250:
                paddle_a.sety(paddle_a.ycor() + 12)

        if s_pressed and not freeze_a:
            if paddle_a.ycor() > -250:
                paddle_a.sety(paddle_a.ycor() - 12)

        # Jogador B
        if up_pressed and not freeze_b:
            if paddle_b.ycor() < 250:
                paddle_b.sety(paddle_b.ycor() + 12)

        if down_pressed and not freeze_b:
            if paddle_b.ycor() > -250:
                paddle_b.sety(paddle_b.ycor() - 12)

        # Movimento da bola
        ball.setx(ball.xcor() + ball.dx)
        ball.sety(ball.ycor() + ball.dy)

    # ----------------------
    # Colisão topo/baixo
    # ----------------------
    if ball.ycor() > 290:
        ball.sety(290)
        ball.dy *= -1

    if ball.ycor() < -290:
        ball.sety(-290)
        ball.dy *= -1

    # ----------------------
    # Gol Jogador A
    # ----------------------
    if ball.xcor() > 590:

        if shield_b:
            shield_b = False
            ball.dx *= -1
            ball.goto(500, 0)

        else:
            ball.goto(0, 0)
            ball.dx = -5
            ball.dy = 5

            score_a += 1

            pen.clear()
            pen.write(
                f"SIGMA: {score_a}  ALFA: {score_b}",
                align="center",
                font=("Courier", 24, "normal")
            )

            goal_pen.clear()
            goal_pen.write(
                "GOOOOL DO SIGMA!",
                align="center",
                font=("Courier", 36, "bold")
            )

            window.update()
            time.sleep(1)
            goal_pen.clear()

            # Poder aleatório a cada 3 gols
            if score_a % 3 == 0:
                power_a = random.choice(powers)

                power_pen.clear()
                power_pen.write(
                    f"SIGMA GANHO: {power_a.upper()}",
                    align="center",
                    font=("Courier", 20, "bold")
                )

    # ----------------------
    # Gol Jogador B
    # ----------------------
    if ball.xcor() < -590:

        if shield_a:
            shield_a = False
            ball.dx *= -1
            ball.goto(-500, 0)

        else:
            ball.goto(0, 0)
            ball.dx = 5
            ball.dy = 5

            score_b += 1

            pen.clear()
            pen.write(
                f"SIGMA: {score_a}  ALFA: {score_b}",
                align="center",
                font=("Courier", 24, "normal")
            )

            goal_pen.clear()
            goal_pen.write(
                "GOOOOL DO ALFA!",
                align="center",
                font=("Courier", 36, "bold")
            )

            window.update()
            time.sleep(1)
            goal_pen.clear()

            # Poder aleatório a cada 3 gols
            if score_b % 3 == 0:
                power_b = random.choice(powers)

                power_pen.clear()
                power_pen.write(
                    f"ALFA: {power_b.upper()}",
                    align="center",
                    font=("Courier", 20, "bold")
                )

    # ----------------------
    # Colisão raquete B
    # ----------------------
    if (
        520 < ball.xcor() < 540 and
        paddle_b.ycor() - 50 < ball.ycor() < paddle_b.ycor() + 50
    ):
        ball.setx(520)

        # Rebater bola
        ball.dx *= -1

        # Aumentar velocidade
        if ball.dx > 0:
            ball.dx += 0.3
        else:
            ball.dx -= 0.3

        if ball.dy > 0:
            ball.dy += 0.3
        else:
            ball.dy -= 0.3

        # Limite máximo
        max_speed = 18

        if abs(ball.dx) > max_speed:
            ball.dx = max_speed if ball.dx > 0 else -max_speed

        if abs(ball.dy) > max_speed:
            ball.dy = max_speed if ball.dy > 0 else -max_speed


    # ----------------------
    # Colisão raquete A
    # ----------------------
    if (
        -540 < ball.xcor() < -520 and
        paddle_a.ycor() - 50 < ball.ycor() < paddle_a.ycor() + 50
    ):
        ball.setx(-520)

        # Rebater bola
        ball.dx *= -1

        # Aumentar velocidade
        if ball.dx > 0:
            ball.dx += 0.3
        else:
            ball.dx -= 0.3

        if ball.dy > 0:
            ball.dy += 0.3
        else:
            ball.dy -= 0.3

        # Limite máximo
        max_speed = 18

        if abs(ball.dx) > max_speed:
            ball.dx = max_speed if ball.dx > 0 else -max_speed

        if abs(ball.dy) > max_speed:
            ball.dy = max_speed if ball.dy > 0 else -max_speed


    # ----------------------
    # FPS
    # ----------------------
    fps_contador += 1

    if time.time() - fps_tempo >= 1:
        fps_atual = fps_contador
        fps_contador = 0
        fps_tempo = time.time()

        fps_pen.clear()
        fps_pen.write(
            f"FPS: {fps_atual}",
            align="left",
            font=("Courier", 16, "normal")
        )

    # ----------------------
    # Limite FPS
    # ----------------------
    time.sleep(1 / 60)