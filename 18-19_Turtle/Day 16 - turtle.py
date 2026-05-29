from turtle import Screen, Turtle

timmy = Turtle()
timmy.shape("turtle")
timmy.color("DeepPink")


def kor():
    print(f"X: {timmy.xcor()}")
    print(f"Y: {timmy.ycor()}")


for i in range(4):
    timmy.left(90)
    timmy.fd(100)


my_screen = Screen()
print(f"Ekraani mõõt: {my_screen.canvheight}")
my_screen.exitonclick()
