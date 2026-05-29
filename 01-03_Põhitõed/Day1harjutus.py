# 🚨 Don't change the code below 👇
year = int(input("Which year do you want to check? "))
# 🚨 Don't change the code above 👆

#Write your code below this line 👇

a = year / 4
aa = a % 2
b = year / 100
bb = b % 2
c = year / 400
cc = c % 2

if aa != 0:
    print("Ei ole liigaasta")
elif bb == 0:
    print("Liigaasta")
elif cc == 0:
    print("Liigaasta")
else:
    print("Ei ole liigaasta")