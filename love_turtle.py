import turtle
import math

# ===================== SETUP =====================
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("❤ Python Love Heart ❤")
screen.setup(width=700, height=700)
screen.tracer(0)  # Matikan update otomatis untuk animasi lebih smooth

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.width(1)

# ===================== FUNGSI HATI =====================
def heart_x(t_val):
    return 16 * math.sin(t_val) ** 3

def heart_y(t_val):
    return (13 * math.cos(t_val)
            - 5 * math.cos(2 * t_val)
            - 2 * math.cos(3 * t_val)
            - math.cos(4 * t_val))

SCALE = 15
STEPS = 300  # jumlah titik di outline hati

def get_heart_points(steps=STEPS):
    points = []
    for i in range(steps + 1):
        angle = 2 * math.pi * i / steps
        x = heart_x(angle) * SCALE
        y = heart_y(angle) * SCALE
        points.append((x, y))
    return points

# ===================== GAMBAR OUTLINE HATI =====================
def draw_outline(points, color="#ff0000", width=2):
    t.penup()
    t.goto(points[0])
    t.pendown()
    t.pencolor(color)
    t.width(width)
    for px, py in points[1:]:
        t.goto(px, py)
    t.goto(points[0])

# ===================== ANIMASI GARIS DARI CENTER =====================
def draw_lines_animation(points):
    cx, cy = 0, -20

    colors = [
        "#ff0000", "#ff1a1a", "#ff3333", "#ff4d4d",
        "#ff6666", "#cc0000", "#e60000", "#b30000",
        "#ff8080", "#ff9999"
    ]

    total = len(points)
    for i, (px, py) in enumerate(points):
        col = colors[i % len(colors)]
        t.penup()
        t.goto(cx, cy)
        t.pendown()
        t.pencolor(col)
        t.width(1)
        t.goto(px, py)

        # Update layar setiap beberapa garis agar terlihat animasi
        if i % 3 == 0:
            screen.update()

# ===================== TEKS CONGRATS =====================
def draw_text():
    t.penup()
    t.goto(0, 230)
    t.pendown()
    t.pencolor("white")
    t.write("for you", align="center",s
            font=("Arial", 26, "bold"))

# ===================== MAIN =====================
print("Menggambar hati... tunggu sebentar!")

heart_points = get_heart_points(STEPS)

# 1. Gambar garis dari center ke setiap titik outline (animasi utama)
draw_lines_animation(heart_points)

# 2. Gambar outline hati di atas garis
draw_outline(heart_points, color="#ff0000", width=2)

# 3. Teks
draw_text()

screen.update()

print("Selesai! Tutup jendela untuk keluar.")
turtle.done()
