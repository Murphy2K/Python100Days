year = int(input("Mis aastat tahad kontrollida? "))

# 1. Kontrolli, kas aasta jagub 4-ga
if year % 4 == 0:
    # 2. Kontrolli reeglit 2 ja 3 (kas jagub 100-ga JA 400-ga)
    if year % 100 == 0:
        if year % 400 == 0:
            print("Liigaasta")
        else:
            print("Ei ole liigaasta")
    else:
        # Kui jagub 4-ga, aga EI JAGU 100-ga, on see liigaasta.
        print("Liigaasta")
else:
    # Kui ei jagu 4-ga, pole vaja teisi tingimusi kontrollida.
    print("Ei ole liigaasta")