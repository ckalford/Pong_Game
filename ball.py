from turtle import Turtle

UP_AND_RIGHT = 45.0
DOWN_AND_RIGHT = 135.0
UP_AND_LEFT = 315.0
DOWN_AND_LEFT = 225.0

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.shape("circle")
        self.pu()
        self.setheading(45)

    def move(self):
        if self.heading() == UP_AND_RIGHT:
            new_x = self.xcor() + 10
            new_y = self.ycor() + 10
            self.goto(new_x, new_y)
        elif self.heading() == UP_AND_LEFT:
            new_x = self.xcor() - 10
            new_y = self.ycor() + 10
            self.goto(new_x, new_y)
        elif self.heading() == DOWN_AND_RIGHT:
            new_x = self.xcor() + 10
            new_y = self.ycor() - 10
            self.goto(new_x, new_y)
        elif self.heading() == DOWN_AND_LEFT:
            new_x = self.xcor() - 10
            new_y = self.ycor() - 10
            self.goto(new_x, new_y)
        self.check_collision()


    def check_collision(self):
        if self.ycor() > 270:
            if self.heading() == UP_AND_RIGHT:
                self.setheading(DOWN_AND_RIGHT)
            elif self.heading() == UP_AND_LEFT:
                self.setheading(DOWN_AND_LEFT)
        elif self.ycor() < -270:
            if self.heading() == DOWN_AND_RIGHT:
                self.setheading(UP_AND_RIGHT)
            elif self.heading() == DOWN_AND_LEFT:
                self.setheading(UP_AND_LEFT)
