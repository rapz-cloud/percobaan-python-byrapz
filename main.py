import turtle as tur
import colorsys as cs
import time

tur.setup(550, 550) 
tur.speed(2
tur.tracer(4) 
tur.width(2)
tur.bgcolor("black")
tur.hideturtle()

radius = 250
layers = 20
petals = 15

for j in range(layers):
    for i in range(petals):
        tur.color(cs.hsv_to_rgb(i / petals, j / layers, 1))
        tur.right(90)
        tur.circle(radius - j * 6, 90)
        tur.left(90)
        tur.circle(radius - j * 6, 90)
        tur.right(180)
        tur.circle(2, 20)
    tur.update()

time.sleep(0.5)

tur.penup()
tur.goto(0, -230)
tur.color("red") 
tur.write("", align="center", font=("Arial", 24, "bold"))

text = "I LOVE YOU"
tur.clear()

#uss
current = ""
for char in text:
    current += char
    tur.clear()
    tur.write(current, align="center", font=("Arial", 24, "bold"))
    time.sleep(0.25)

tur.done()
