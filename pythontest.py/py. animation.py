import turtle as t
t.color ("black")
t.speed(0)
t.pensize (5)
t.ondrag (t.goto)
t.shapesize (2)
writer = t.Turtle()
writer.hideturtle()
writer.speed (3)
writer.penup()
writer.goto (-420, -415)
writer.hideturtle()
writer.write("W = RED\nS = ORANGE\nA = YELLOW\nQ = BLUE\nE = LIGHT BLUE\nD = GREEN\nR = PURPLE\nC = CLEAR ALL\nX = UNDO\nT = BLACK")
SCREENHEIGHT = 850
SCREENWIDTH = 850
t.setup (SCREENWIDTH, SCREENHEIGHT)
screen = t.Screen()
BG = screen.bgcolor("white")


def undo():
    t.undo()

def clear ():
    t.clear()



t.onkey (undo, "x" )
t.onkey (clear, "c")

t.listen()

t.teleport (-424, -416)
lenght = 840
for _ in range (4) :
    t.forward (lenght)
    t.left(90)
t.teleport (0, 0)

def f ():
    t.penup()

f()

def g ():
    t.pendown()

g()

t.onkeypress (f, "f")
t.onkeypress (g, "g")


def w ():
    t.color ("red")

w()

def s ():
    t.color ("orange")

s()

def a ():
    t.color ("yellow")

a()

def d () : 
    t.color ("green")

d()

def e (): 
    t.color ("light blue")

e()

def q ():
    t.color ("blue")

q()

def r ():
    t.color ("purple")

r()

def set_black ():
    t.color ("black")


t.onkey (w, "w")
t.onkey (s, "s")
t.onkey (a, "a")
t.onkey (d, "d")
t.onkey (e, "e")
t.onkey (q, "q")
t.onkey (r, "r")
t.onkey (set_black, "t")

t.listen()


t.mainloop()