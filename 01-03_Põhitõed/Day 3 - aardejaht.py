print('''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.") 

#https://www.draw.io/?lightbox=1&highlight=0000ff&edit=_blank&layers=1&nav=1&title=Treasure%20Island%20Conditional.drawio#Uhttps%3A%2F%2Fdrive.google.com%2Fuc%3Fid%3D1oDe4ehjWZipYRsVfeAx2HyB7LCQ8_Fvi%26export%3Ddownload

print("Where do you want to go?")
print("1 - to go Left")
print("2 - to go Right")
esimene = int(input(" "))
if esimene == 2:
  print("You fell in hole and game is over.")
else:
  print("You arrived near lake. What you want to do?")
  print("1 - Swim")
  print("2 - Wait boat")
  teine = int(input(" "))
  if teine == 1:
    print("Shark come and eat you. Game over.")
  else:
    print("You are now near 3 similar houses. ")
    print("1 - with red door.")
    print("2 - with yellow door.")
    print("3 - with blue door.")
    kolmas = int(input("Witch one you select? "))
    if kolmas == 1:
      print("Room is full with fire. \nYour burned. \nGame over.")
    elif kolmas == 2:
      print("Congratulations! \nYou found room full of gold and treasures! \nYou won the game!")
    elif kolmas == 3:
      print("Room is full of angry beasts and they ate you. \nGame over.")
    else:
      print("Game over.")