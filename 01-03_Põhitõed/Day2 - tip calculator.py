print("Tere tulemast tip-i kalkulaatorisse!")
arve_kokku = float(input("Kui palju oli arve kokku? "))
tip = int(input("Kui palju tip-i taha jätta? 10, 12 või 15? "))
inimesi = int(input("Kui mitme peale arve jagatakse? "))
kogu_summa = arve_kokku * (1 + tip / 100)
summa_inimese_kohta = kogu_summa / inimesi
nagu = f"{summa_inimese_kohta:.2f}"

print(f"Iga inimene peab maksma {nagu}eurot")