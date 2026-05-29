import random
import turtle
from turtle import Screen, Turtle

screen = Screen()
screen.setup(width=500, height=400)
is_race_on = False
user_pet = screen.textinput(
    title="Märgi oma panus",
    prompt="Mis värvi kilpkonn võidab? Märgi ära värv: ",
    # red, orange, yellow, green, blue, purple",
)
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
y_pos = [-190, -127, -63, 0, 63, 127, 190]
all_turtles = []


for turtle_index in range(0, 6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[turtle_index])
    new_turtle.penup()
    new_turtle.goto(x=-440, y=y_pos[turtle_index])
    all_turtles.append(new_turtle)

if user_pet:
    is_race_on = True

while is_race_on:
    for turtle in all_turtles:
        if turtle.xcor() > 440:
            winning_color = turtle.pencolor()
            if winning_color == user_pet:
                print(f"Palju õnne! Võitja on {winning_color}.")
            else:
                print(f"Kaotasid. Võitja on {winning_color}")
            is_race_on = False
        samm = random.randint(0, 10)
        turtle.forward(samm)

screen.exitonclick()
