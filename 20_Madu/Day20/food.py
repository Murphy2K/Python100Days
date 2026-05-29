from turtle import Turtle


class Food:
    def __init__(self):
        self.food = Turtle("circle")
        self.food.color("red")
        self.food.penup()
        self.food.shapesize(0.5, 0.5)
        self.food.goto(0, 0)
