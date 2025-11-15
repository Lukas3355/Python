import turtle as t 
t.color ("black")
t.speed (0)


def draw_square(size=30) :
    for _ in range (4):
        t.forward(size)
        t.left(90)   
    t.forward (size)

def draw_line_of_squares(num=10, size=30):
    for _ in range (num):
        draw_square(size)

def draw_lines_of_squares(lines=10, squares=10, size=30):
    height = lines * size
    width = squares * size
    t.teleport(-width / 2, height / 2)
    for _ in range (lines):
        draw_line_of_squares(squares, size)
        t.teleport(t.xcor() - size * squares, t.ycor() - size)

draw_lines_of_squares(10,  10, 30)
t.hideturtle()

t.exitonclick()
