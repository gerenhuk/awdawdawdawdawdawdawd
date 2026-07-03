import turtle
class Painter:
    def __init__(self):
        self.__t = turtle.Turtle()
    def goto(self, x, y):
        self.__t.penup()
        self.__t.goto(x, y)
        self.__t.pendown()
    def set_color(self, color):
        self.__t.color(color)
    def heading(self, h):
        self.__t.setheading(h)
    def forward(self, length):
        self.__t.fd(length)
    def draw_rect(self, width, height, color):
        self.set_color(color)
        self.__t.begin_fill()
        for _ in range(2):
            self.forward(width)
            self.__t.rt(90)
            self.forward(height)
            self.__t.rt(90)
        self.__t.end_fill()
    def draw_circle(self, x, y, radius, color):
        self.set_color(color)
        self.goto(x, y)
        self.__t.begin_fill()
        self.__t.circle(radius)
        self.__t.end_fill()


painter = Painter()


def draw_flower(x, y, petal_color):
    # Стебло
    painter.heading(0)
    painter.goto(x - 10, y)
    painter.draw_rect(20, 200, "green")

    # Листок
    painter.goto(x + 10, y - 120)
    painter.heading(45)
    painter.draw_rect(100, 100, "green")

    # Пелюстки (форма така сама)
    painter.heading(0)
    painter.goto(x, y + 50)
    for i in range(6):
        painter.heading(i * 60)
        painter.draw_rect(100, 130, petal_color)
        painter.forward(20)

    # Серединка
    painter.draw_circle(x - 35, y + 40, 50, "yellow")


draw_flower(-250, 0, "#f57f17")
draw_flower(0, 0, "303f9f")
draw_flower(250, 0, "#0096888")

turtle.done()