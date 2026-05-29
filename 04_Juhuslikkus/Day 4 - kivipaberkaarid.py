rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

fuck = '''
FUCK YOU!
........................./´¯/) 
......................,/¯..// 
...................../..../ / 
............./´¯/'...'/´¯¯`·¸ 
........../'/.../..../......./¨¯\ 
........('(...´(..´......,~/'...') 
.........\.................\/..../ 
..........''...\.......... _.·´ 
............\..............( 
..............\.............\ 
'''
import random 
print("Tere! Mängime kivi-pabed-käärid mängu")
a = int(input("Vali: \nkivi - 0\npaber - 1\nkäärid - 2\n"))
b = random.randint(0, 2)


#=====================================================
if a == 0:
  print("Sina valisid\n", rock)       #SINA KIVI
  if b == 2:
    print("Arvuti valis\n", scissors)
    print("Võitsid!")                 #ARVUTI KÄÄRID
  elif b == 1:
    print("Arvuti valis\n", paper)
    print("Kaotasid")                 #ARVUTI pabed
  elif b == 0:
    print("Arvuti valis\n", rock)
    print("Viik")                     #ARVUTI kivi
#=====================================================
elif a == 1:
  print("Sina valisid\n", paper)      #SINA PABER
  if b == 0:
    print("Arvuti valis\n", rock)
    print("Võitsid!")                 #ARVUTI KIVI
  elif b == 2:
    print("Arvuti valis\n", scissors)
    print("Kaotasid")                 #ARVUTI käärid
  elif b == 1:
    print("Arvuti valis\n", paper)
    print("Viik")                     #ARVUTI paber
#=====================================================
elif a == 2:
  print("Sina valisid\n", scissors)   #SINA KÄÄRID
  if b == 1:
    print("Arvuti valis\n", paper)
    print("Võitsid!")                 #ARVUTI PABER
  elif b == 0:
    print("Arvuti valis\n", rock)
    print("Kaotasid")                 #ARVUTI kivi
  elif b == 2:
    print("Arvuti valis\n", scissors)
    print("Viik")                     #ARVUTI käärid
#====================================================
else:
  print(fuck)