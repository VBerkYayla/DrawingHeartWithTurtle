import turtle

## Create the screan and turtle (We are handling turtle differently so that it does not interfere with the turtle we imported)
t = turtle.Turtle()
sc = turtle.Screen()
## Screen settings
sc.bgcolor("black")
t.color("white")

## Function that draws the curves of the heart
def curve():
    for i in range(200):
        t.right(1)
        t.forward(1)

## Heart drawing and color section
t.begin_fill()
t.fillcolor("red")
t.left(140)
t.forward(113)
curve()
t.left(120)
curve()
t.forward(112)
t.end_fill()

## Writing on the heart
t.up()
t.setpos(0,90)
t.down()
t.color("black")
t.write(str(input("Enter the name of the person you love: ")), align="center", font=("Arial", 15, "bold"))
t.end_fill()
t.hideturtle()  ## Hide the turtle

turtle.done() ## This is important line because you do not write the line screen will close and you will not see the name




