# 🚨 Don't change the code below 👇
row1 = ["⬜️","⬜️","⬜️"]
row2 = ["⬜️","⬜️","⬜️"]
row3 = ["⬜️","⬜️","⬜️"]
map = [row1, row2, row3]
print(f"{row1}\n{row2}\n{row3}")
position = input("Where do you want to put the treasure? ")
# 🚨 Don't change the code above 👆

#Write your code below this row 👇

#SEE ON ÕIGE!!!!

tulp = int(position[0])
rida = int(position[1])




#VERSIOON 1

valitud_rida = map[rida -1]
valitud_rida[tulp -1 ] = "X"



'''
#VERSIOON 2

map[rida -1][tulp -1] = "X"


'''



'''

#SEE ON MINU ARETUS


print("rida ", b, " tulp ", a )

if b == 1:
  #row1
  print("Rida 1")
  if a == 1:
    print("Tulp 1")
    row1[0] = 'X'
  elif a == 2:
    print("Tulp 2")
    row1[1] = 'X'
  elif a == 3:
    print("Tulp 3")
    row1[2] = 'X'
  else:
    print("Vale!!")

elif b == 2:
  #row2
  print("Rida 2")
  if a == 1:
    print("Tulp 1")
    row2[0] = 'X'
  elif a == 2:
    print("Tulp 2")
    row2[1] = 'X'
  elif a == 3:
    print("Tulp 3")
    row2[2] = 'X'
  else:
    print("Vale!!")

elif b == 3:
  #row3
  print("Rida 3")
  if a == 1:
    print("Tulp 1")
    row3[0] = 'X'
  elif a == 2:
    print("Tulp 2")
    row3[1] = 'X'
  elif a == 3:
    print("Tulp 3")
    row3[2] = 'X'
  else:
    print("Vale!!")

else:
  print("Vale!")



'''




#Write your code above this row 👆

# 🚨 Don't change the code below 👇
print(f"{row1}\n{row2}\n{row3}")