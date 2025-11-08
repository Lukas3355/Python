# /// pythonthx
# requires-python = ">=X.XX" TODO: Update this to the minimum Python version you want to support
# dependencies = [
#   TODO: Add any dependencies your script requires
# ]
# ///

import turtle as t 
t.color ("black")
t.speed (0)


  
def draw_square(size=30) :
    for _ in range (4):
        t.forward(size)
        
        t.left(90)   
    t.forward (size)

for _ in range (10):
    draw_square(30)

t.teleport(-300,0)
for _ in range (10):
    draw_square(30)


  



t.exitonclick()
