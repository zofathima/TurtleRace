from turtle import Turtle
class RaceTurtle(Turtle):
    def __init__(self,color, y_cor):
        super().__init__()
        self.shape("turtle")
        self.color(color)
        self.penup()
        self.goto(-300, y_cor)