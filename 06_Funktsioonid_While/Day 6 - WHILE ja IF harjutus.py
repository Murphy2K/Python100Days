def turn_right():
    turn_left()
    turn_left()
    turn_left()
    
def jump():
    turn_left()
    move()
    turn_right()
    move()
    turn_right()
    move()
    turn_left()

while not at_goal():			#robot kõnnib kuni finish
    if wall_in_front() == True:		#Kui sein on ees läheb mööda "jump()"
        print("Sein!")
        jump()
    elif front_is_clear() == True:	#Kui seina pole läheb otse "move()"
        print("Edasi")
        move()