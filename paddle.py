from turtle import Turtle

# STARTING_PADDLE_CORDS = [(350, 0), ]

class Paddle(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.shape("square")
        self.pu()
        self.setheading(90)
        self.turtlesize(stretch_wid=1, stretch_len=5)
        self.setpos(350, 0)

    def up(self):
        self.forward(20)

    def down(self):
        self.back(20)

