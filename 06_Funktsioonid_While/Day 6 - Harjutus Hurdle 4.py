def turn_right():
    turn_left()
    turn_left()
    turn_left()
while not at_goal():
    if front_is_clear() and not is_facing_north():
        move()
    elif is_facing_north() and wall_in_front():
        turn_right()
        move()
        turn_right()
        while  front_is_clear():
            move()
        turn_left()
    elif wall_in_front():
        turn_left()
        move()
        while wall_on_right():
            move()
    elif is_facing_north() and right_is_clear():
        turn_right()
        move()
        turn_right()
        while  front_is_clear():
            move()
        turn_left()
