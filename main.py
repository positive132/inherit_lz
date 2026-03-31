import turtle
from clases import Square
from clases import Quadrilateral

def main():
    screen = turtle.Screen()
    screen.bgcolor("White")
    square_1 = Square('blue', 4, True, 100)
    square_1.info()
    square_1.draw()

    quadrilateral_1 = Quadrilateral("black", 2, False, 120, 200, 155, 170)
    quadrilateral_1.info()
    quadrilateral_1.draw()

    turtle.done()

if __name__ == "__main__":
    main()