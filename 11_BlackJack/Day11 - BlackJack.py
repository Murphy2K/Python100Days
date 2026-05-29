import random

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
player1 = []
player2 = []
players = [player1, player2]


# Jagab 1 kaarti mõlemale mängijale
'''
def jaga_kaart():
    player1.append(random.choice(cards))
    player2.append(random.choice(cards))
'''

# Uus funktsioon, mis jagab ÜHE kaardi konkreetsele listile
def joonista_kaart(cards_list):
    cards_list.append(random.choice(cards))

# Mängu alustamise loogika (tegelikus koodis)
# Algul jagatakse mõlemale 2 kaarti
joonista_kaart(player1)
joonista_kaart(player1)
joonista_kaart(player2)
joonista_kaart(player2)



# Arvutab kaartide summa
def arvuta_summa(lst):
    current_score = sum(lst)
    assa_kogus = lst.count(11)

    # Ässa (11) käitlemise loogika tuleb SIIN
    while current_score > 21 and assa_kogus > 0:
        current_score-= 10
        assa_kogus -= 1

    return current_score

# Valib mängija korda mööda.
def card_list():
    for i, lst in enumerate(players, start=1):
        current_score = arvuta_summa(lst)
        print(f"Kaartide summa Player{i}: {current_score}")


def naita_seisu(player1, player2):
    # Näita mängija kaarte
    print(f"Sinu kaardid: {player1}, Lõppsumma: {arvuta_summa(player1)}")

    # Näita diileri esimest kaarti, ülejäänud peida
    print(f"Diileri esimene kaart: [{player2[0]}, ?]")


def diileri_mäng(player2):
    dealer_score = arvuta_summa(player2)


    # Diiler mängib seni, kuni skoor on alla 17 JA skoor ei ole veel bust (> 21)
    while dealer_score != 0 and dealer_score < 17:
        print("Diiler võtab kaardi juurde...")
        joonista_kaart(player2)  # Lisa kaarte juurde
        dealer_score = arvuta_summa(player2)

    if dealer_score > 21:
        print(f"Diiler läks lõhki! Kaardid: {player2}")


    else:
        print(f"Diiler jääb {dealer_score} peale.")

    return dealer_score


def player_mäng(player1):
    player_score = arvuta_summa(player1)

    # Määrame, kas mängija tahab veel kaarte, alustades True-ga
    is_playing = True

    # 1. Parandatud WHILE-tingimus: Tsükkel kestab seni, kuni mängija mängib JA skoor on alla 21
    while is_playing and player_score < 21:

        # Näita praegust seisu enne küsimist
        print(f"Sinu praegune skoor: {player_score}")
        a = input("Kas soovid kaarti juurde? J või E ")

        if a.upper() == "J":
            joonista_kaart(player1)
            player_score = arvuta_summa(player1)

            if player_score > 21:
                print(f"Sinu lõplik skoor: {player_score}. Läksid lõhki! Mäng läbi.")
                is_playing = False  # Lõpetab while-tsükli
            # Kui skoor on 21, while-tsükkel peatub automaatselt järgmise kontrolliga.

        elif a.upper() == "E":
            # 3. Viga PARANDATUD: Kui vastab 'E', lõpetab while-tsükli.
            is_playing = False

        else:
            print("Palun sisesta 'J' või 'E'.")  # Kasulik veakäsitlus

    # 4. Mängu lõpp: Kui tsükkel peatub ja skoor EI ole lõhki, prindi lõplik skoor.
    if player_score <= 21:
        print(f"Mängija jääb seisuga {player_score}.")

    return player_score

def vordle_mangijaid(dealer_score, player_score):
    if player_score > dealer_score:
        print(f"Diileril on {dealer_score} ja mängijal on {player_score}. Mängija võitis!")
    elif player_score < dealer_score:
        print(f"Diileril on {dealer_score} ja mängijal on {player_score}. Diiler võitis!")
    elif player_score == dealer_score:
        print(f"Diileril on {dealer_score} ja mängijal on {player_score}. Viik!!")


# Mängu käivitus
naita_seisu(player1, player2)


dealer_final_score = 0  # Defineerime muutuja ette
player_final_score = player_mäng(player1)

if player_final_score > 21:
    # Mängija läks lõhki, võidab diiler.
    print("Diiler võidab, sest mängija läks lõhki.")
    # Siin ei ole vaja diileri mängu enam käivitada.

else:
    # Mängija ei läinud lõhki, nüüd mängib diiler.
    dealer_final_score = diileri_mäng(player2)

    if dealer_final_score > 21:
        # DIILER LÄKS LÕHKI!
        print("Diiler läks lõhki! Mängija võidab!")
    else:
        # Lõplik võrdlus (Seda sa juba tead):
        vordle_mangijaid(dealer_final_score, player_final_score)


