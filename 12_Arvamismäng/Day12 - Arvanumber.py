import random
num = random.randint(0,100)
elud = 10
print(' --- Tere tulemast "Arva ära number" --- ')
raskus = input('Kas "kerge"(10 elu) või "raske"(5 elu) ? ').lower().strip()
if raskus == "raske":
  elud = 5
while elud > 0:
    try:
        pakkumine = int(input("Paku mingi number: "))
    except ValueError:
        print("Viga! Palun sisesta täisarv")
    if pakkumine == num:
        print(f"Õige! Minu mõeldud number oli {num}")
        break
    elif pakkumine < num:
        print("vale! Minu mõeldud number on suurem.")
        elud = elud - 1
        if elud == 0:
            print(f"Kaotasid! Mäng läbi. Õige vastus oli {num}")
    elif pakkumine > num:
        print("Vale Minu mõeldud number on väiksem.")
        elud = elud - 1
        if elud == 0:
            print(f"Kaotasid! Mäng läbi. Õige vastus oli {num}")
