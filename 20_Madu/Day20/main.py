# main.py
# Importeerime Screen mooduli turtle'ist ekraani haldamiseks
# Importeerime time mooduli, et saaksime mängu kiirust reguleerida
import time
from turtle import Screen

# Importeerime Snake klassi meie snake.py failist
from snake import Snake

# --- Ekraani seadistamine ---
screen = Screen()
screen.setup(width=600, height=600)  # Seab ekraani suuruse
screen.bgcolor("black")  # Seab taustavärvi mustaks
screen.title("Ussimäng")  # Seab akna pealkirja
screen.tracer(0)  # Lülitab automaatse ekraani uuendamise välja.
# See võimaldab meil animatsiooni sujuvamaks muuta,
# uuendades ekraani käsitsi (screen.update()).

# --- Mängu objektide loomine ---
# Loome Snake objekti snake.py failist. See loob ja paigutab ussi ekraanile.
uss = Snake()

# --- Klaviatuuri juhtimine ---
screen.listen()  # Paneb ekraani kuulama klaviatuuri sündmusi
# Seadistame klahvivajutused, et need kutsuksid esile ussi vastavaid liikumismeetodeid
screen.onkey(uss.up, "Up")  # Kui vajutada "Up" noolt, kutsutakse välja uss.up()
screen.onkey(uss.down, "Down")  # Kui vajutada "Down" noolt, kutsutakse välja uss.down()
screen.onkey(uss.left, "Left")  # Kui vajutada "Left" noolt, kutsutakse välja uss.left()
screen.onkey(
    uss.right, "Right"
)  # Kui vajutada "Right" noolt, kutsutakse välja uss.right()

# --- Mängu põhi tsükkel ---
game_is_on = True  # Lipp, mis kontrollib, kas mäng jookseb
while game_is_on:
    screen.update()  # Uuendab ekraani, et näidata kõigi objektide uusi asukohti.
    # Seda kutsutakse pärast seda, kui kõik objektid on liigutatud.
    time.sleep(0.1)  # Aeglustab mängu kiirust. Väiksem väärtus tähendab kiiremat mängu.

    uss.move()  # Kutsume ussi objekti move() meetodit, et uss liiguks.

    # --- TODO: Toidu ja kokkupõrgete loogika ---
    # Järgmised osad on kommentaarides, sest neid pole veel implementeeritud.
    # Need on kohad, kus lisada funktsionaalsust toidu söömiseks, ussi kasvatamiseks
    # ja kokkupõrgete tuvastamiseks seinte või enda kehaga.

    # --- Toidu söömine ja ussi kasvatamine ---
    # if uss.head.distance(toit) < 15: # Kontrollib, kas ussi pea on toidule piisavalt lähedal
    #     uss.extend() # Kui sööb, lisame ussile uue kehaosa
    #     toit.refresh() # Liigutame toidu uude juhuslikku kohta
    #     # Skoori uuendamine jne.

    # --- Kokkupõrge seinaga ---
    # if uss.head.xcor() > 280 or uss.head.xcor() < -280 or uss.head.ycor() > 280 or uss.head.ycor() < -280:
    #     # Kui pea on ekraani servast väljas, mäng lõppeb
    #     game_is_on = False
    #     # Siia võiks lisada mängu lõpetamise teate

    # --- Kokkupõrge enda vastu ---
    # for segment in uss.segments[1:]: # Kontrollime kõiki segmente peale pea (segments[0])
    #     # Kui pea kaugus mõnest kehasegmendist on väiksem kui 10 pikslit
    #     if uss.head.distance(segment) < 10:
    #         game_is_on = False # Mäng lõppeb
    #         # Siia võiks lisada mängu lõpetamise teate

# Kui mäng lõppeb (game_is_on muutub False), siis ekraan jääb avatuks klõpsamiseni
screen.exitonclick()
