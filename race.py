
from TurtleModel import RaceTurtle
from turtle import  Screen
import random



screen= Screen()
userbet = screen.textinput("Bet", "Type the color of the turtle you think will win")

colors= ["indigo", "maroon", "skyblue", "pink", "purple", "teal"]
y_cor= [50, 100, 150, 0, -50, -100]
turtles = []
for i in range(0,6):
    turtle1 = RaceTurtle(colors[i], y_cor[i])
    turtles.append(turtle1)

isRaceOn = False
if userbet:
    isRaceOn = True

while isRaceOn:
    for turtle in turtles:
        turtle.forward(random.randint(1,10))
        if turtle.xcor()>= 300:
            isRaceOn = False
            print(f"{turtle.pencolor()} Turtle won the race")

            if turtle.color() == userbet:
                print("You win!")
            else:
                print("You lost")
            break


screen.exitonclick()
