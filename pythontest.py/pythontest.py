import turtle

def draw_square(t, size):
    for _ in range(4):
        t.forward(size)
        t.right(90) 
    t.forward(size)

def draw_filled_square(t, size):
    t.begin_fill()
    draw_square(t, size)
    t.end_fill()

def main():
    screen = turtle.Screen()
    screen.title("Turtle Drawing")
    screen.bgcolor("gray")
    
    t = turtle.Turtle()
    t.speed(0)
    t.color("blue")
    t.pensize(2)
    t.fillcolor("blue")

    size = 100
    
    t.teleport(-4 * size, 4 * size)
    for row in range(8):
        for col in range(8):
            if (0 + col) % 2 == 0:
                draw_filled_square(t, size)
            else:
                draw_square(t, size)
        t.teleport(-4 * size, 4 * size - (row + 1) * size)
    
    screen.mainloop()

main()