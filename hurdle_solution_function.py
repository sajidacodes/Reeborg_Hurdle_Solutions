# Hurdle Solution using a jump() function
# This version defines a custom function to make the code reusable and cleaner.
# The robot repeats the jump until it reaches the goal.

def turn_right():
    turn_left()
    turn_left()
    turn_left()
def jump():
    move()
    turn_left()
    move()
    turn_right()
    move()
    turn_right()
    move()
    turn_left()
    
while not at_goal():
    jump()