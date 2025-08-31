Your Turtle Race To-Do List
Step 1: The Blueprint (RaceTurtle Class)

[ ] In a new file, import the Turtle class from the turtle module.

[ ] Create a new class called RaceTurtle that inherits from Turtle by writing (Turtle).

[ ] Inside your RaceTurtle class, write an __init__ method that takes color and y_coordinate as inputs.

[ ] Inside __init__, use self to set the turtle's shape to "turtle".

[ ] Use self to set the turtle's color to the color that was passed in.

[ ] Use self to lift the turtle's pen up.

[ ] Use self to move the turtle to a starting position of x=-300 and the y_coordinate that was passed in.

Step 2: The Main Game Setup

[ ] Import the random module.

[ ] Set up the screen using turtle.Screen().

[ ] Use screen.textinput to ask the user to bet on a turtle color.

[ ] Create a list of colors (e.g., red, orange, yellow, etc.).

[ ] Create a list of starting y positions for each turtle.

[ ] Create an empty list called all_turtles.

[ ] Use a for loop to go through your list of colors.

[ ] Inside the loop, create a new RaceTurtle object for each color and position.

[ ] Add each new RaceTurtle object to your all_turtles list.

Step 3: The Race!

[ ] Create a variable called is_race_on and set it to False.

[ ] Use an if statement to check if the user made a bet. If they did, set is_race_on to True.

[ ] Create a while loop that will run as long as is_race_on is True.

[ ] Inside the while loop, use a for loop to go through every single turtle in your all_turtles list.

[ ] Inside the for loop, make the turtle move forward by a random amount.

[ ] After the turtle moves, use an if statement to check if its x_coordinate is greater than or equal to 300.

[ ] If the turtle has reached the end, set is_race_on to False.

[ ] Inside that same if statement, use another if/else to check if the turtle's color matches the user's bet and print if they won or lost.

Step 4: The Final Step

[ ] At the very end of your code, use screen.exitonclick() to keep the window open after the race.