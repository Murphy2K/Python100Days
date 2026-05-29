#Password Generator Project
import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters= int(input("How many letters would you like in your password?\n")) 
nr_symbols = int(input("How many symbols would you like?\n"))
nr_numbers = int(input("How many numbers would you like?\n"))

#Eazy Level - Order not randomised:
#e.g. 4 letter, 2 symbol, 2 number = JduE&!91


#Hard Level - Order of characters randomised:
#e.g. 4 letter, 2 symbol, 2 number = g^2jk8&P

password = []

for tahed in range(nr_letters):
    tahed = random.randint(0, len(letters)-1)
    password.append(letters[tahed])

for numb in range(nr_numbers):
    numb = random.randint(0, len(numbers)-1)
    password.append(numbers[numb])

for symb in range(nr_symbols):
    symb = random.randint(0, len(symbols)-1)
    password.append(symbols[symb])


for word in range(len(password)):
    word = random.randint(0, len(password)-1)
    print(f"{password[word]}", sep=' ', end='', flush=True)
    password.remove(password[word])


'''
Mis see teeb. 
Esiteks teeb tühja listi "password"
siis võtab suvalised tähed listist "letters" ja lisab need "password" listi..
siis võtab suvalised numbrid listist "numbers" ja lisab need "password" listi..
siis võtab suvalised sümbolid listist "symbols" ja lisab need "passowrd" listi..
siis hakkab välja printima suvalises järjekorras märke ja samal ajal eemaldab selle "password" listist et ei tuleks kordus märke
'''