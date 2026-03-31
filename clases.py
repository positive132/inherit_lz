import turtle
class Square():
    def __init__(self, color, border_width, filled, side_size_a):
        self.color = color
        self.border_width = border_width
        self.filled = filled
        self.side_size_a = side_size_a
    def draw(self):
        a = turtle.Turtle()
        a.speed(10)
        a.pensize(self.border_width)
        a.color(self.color)
        a.penup()
        a.goto(-150, 0)
        a.pendown()
        if self.filled:
            a.begin_fill()    
        for _ in range(4):
            a.forward(self.side_size_a)
            a.left(90)   
        if self.filled:
            a.end_fill()    
        a.hideturtle()
    def info(self):
        print(f"Информация:\n Цвет: {self.color},\n Толщина: {self.border_width},\n Заливка: {self.filled},\n Размер стороны а: {self.side_size_a} ")

class Quadrilateral(Square):
    def __init__(self, color, border_width, filled, side_size_a, side_size_b, side_size_c, side_size_d):
        super().__init__(color, border_width, filled, side_size_a)
        self.side_size_b = side_size_b
        self.side_size_c = side_size_c
        self.side_size_d = side_size_d
    def draw(self):
        a = turtle.Turtle()
        a.speed(10)
        a.pensize(self.border_width)
        a.color(self.color)
        a.penup()
        a.goto(100, 0)
        a.pendown()
        if self.filled:
            a.begin_fill()
        a.forward(self.side_size_a)
        a.left(80)
        a.forward(self.side_size_b)
        a.left(110)
        a.forward(self.side_size_c)
        a.left(80)
        a.forward(self.side_size_d)
        if self.filled:
            a.end_fill()
        a.hideturtle()
    def info(self):
        print(f"Информация:\n Цвет литерала: {self.color},\n Толщина: {self.border_width},\n заливка: {self.filled},\n размер стороны а: {self.side_size_a},\n размер стороны б: {self.side_size_b},\n размер стороны в: {self.side_size_c},\n размер стороны д: {self.side_size_d} ")

