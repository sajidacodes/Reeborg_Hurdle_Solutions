# Hurdle Solution using a while True loop
# This version directly repeats the jump steps in the loop without using a custom function.
# The program stops when the robot reaches the goal

def turn_right():
    turn_left()
    turn_left()
    turn_left()

while True:
    move()
    turn_left()
    move()
    turn_right()
    move()
    turn_right()
    move()
    turn_left()
    
    if at_goal():
       break