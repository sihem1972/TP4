import turtle
skk=turtle.Turtle()
skk.shape("turtle")
pensize=float(input("enter size:"))
skk.speed(1)
pencolors=["blue","red","green","pink","cyan","yellow","orange","violet" ]
for i in range(8):
    skk.pencolor(pencolors[i])
    pensize=float(input("enter pen size:"))
    skk.forward(pensize)
    skk.right(45)
turtle.done()
