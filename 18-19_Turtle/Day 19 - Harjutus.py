from turtle import Screen, Turtle

tim = Turtle()
screen = Screen()


def move_forward():
    tim.forward(10)


def move_back():
    tim.backward(10)


def keera_paremale():
    tim.right(15)


def keera_vasakule():
    tim.left(15)


def puhasta():
    tim.clear()
    tim.penup()
    tim.home()
    tim.pendown()


screen.listen()
screen.onkey(key="w", fun=move_forward)
screen.onkey(key="s", fun=move_back)
screen.onkey(key="d", fun=keera_paremale)
screen.onkey(key="a", fun=keera_vasakule)
screen.onkey(key="c", fun=puhasta)
screen.exitonclick()
