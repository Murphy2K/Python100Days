import random
import turtle

"""
import colorgram

# 1. Seadistus
turtle.colormode(255)
tim = turtle.Turtle()
tim.speed("fastest")

colors = colorgram.extract("pilt.jpg", 15)

rgb_colors = []

for color in colors:
    r = color.rgb.r
    g = color.rgb.g
    b = color.rgb.b

    # Tee neist üks tuppel ja lisa nimekirja
    new_color = (r, g, b)
    rgb_colors.append(new_color)

print(rgb_colors)
screen = turtle.Screen()
screen.exitonclick()
"""

color_list = [
    (82, 73, 70),
    (250, 249, 249),
    (209, 172, 140),
    (36, 22, 17),
    (97, 51, 37),
    (200, 108, 77),
    (174, 172, 173),
    (24, 21, 22),
    (218, 216, 217),
    (245, 246, 246),
    (86, 82, 83),
    (3, 3, 5),
    (9, 10, 9),
    (231, 186, 146),
    (167, 169, 168),
]

turtle.colormode(255)
tim = turtle.Turtle()
tim.speed("fastest")
tim.hideturtle()
tim.penup()
algus_x = -225
algus_y = -225

for rea_number in range(10):
    tim.teleport(algus_x, algus_y + (rea_number * 50))
    for tapi_number in range(10):
        tim.dot(20, random.choice(color_list))
        tim.forward(50)


screen = turtle.Screen()
screen.exitonclick()
