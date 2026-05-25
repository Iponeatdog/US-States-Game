from turtle import Turtle

class WinText(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.write("YOU WIN!!", align="center", font=("Verdana", 100, "normal"))