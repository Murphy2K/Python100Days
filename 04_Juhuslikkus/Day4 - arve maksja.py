# Split string method
names_string = input("Give me everybody's names, separated by a comma. ")
names = names_string.split(", ")
# 🚨 Don't change the code above 👆

#Write your code below this line 👇
import random

a = (len([names])-1)

b = random.randint(0, a)

print(f"{names[a]} is going to buy the meal today!")


#SAMA TULEMUS - ERINEV FUNKTSIOON

kes_maksab_arve = random.choice(names)
print(kes_maksab_arve + " is going to buy the meal today!")