# From Day 16 onwards, you will be creating your own PyCharm projects from scratch.
# Instead of using templates that I have created for you.
# It will be another step in your journey as a developer!
# But don't worry, I will explain how to do everything in the video tutorials on Udemy.
from turtle import Turtle, Screen

timmy = Turtle()
print(timmy)

my_screen = Screen()
timmy.color("blue")
timmy.shape("turtle")
timmy.speed(10)

press = True
a = input("press w to go forward ")
print(a)
if press == True and a == "w":
    timmy.forward(100)
# Move timmy around the screen
timmy.forward(100)   # Move forward 100 pixels
timmy.right(90)      # Turn right 90 degrees
timmy.forward(100)
timmy.left(45)       # Turn left 45 degrees
#timmy.backward(50)   # Move backward 50 pixels

print(my_screen.canvheight)
my_screen.exitonclick()
