# snake.py
# Importeerime Turtle mooduli, mida kasutame ekraani ja ussi kujutamiseks
from turtle import Turtle

# Konstantsed väärtused, mida kasutame mängus
MOVE_DISTANCE = 20  # Kui palju piksendab uss ühe sammuga
UP = 90  # Nurk üles liikumiseks
DOWN = 270  # Nurk alla liikumiseks
LEFT = 180  # Nurk vasakule liikumiseks
RIGHT = 0  # Nurk paremale liikumiseks


class Snake:
    """
    Snake klass kontrollib ussi loomist, liikumist ja kasvatamist.
    Uss koosneb mitmest valgest ruudukujulisest segmendist.
    """

    def __init__(self):
        """
        Konstruktor: loob ussi algse oleku.
        - Loob tühja listi self.segments, kuhu salvestatakse kõik ussi kehaosad.
        - Kutsub välja create_snake() meetodi, et luua ussi algne keha.
        - Salvestab esimese segmendi (ussi pea) muutujasse self.head.
        """
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]

    def create_snake(self):
        """
        Loob ussi algse keha, mis koosneb kolmest segmendist.
        Segmendid paigutatakse horisontaalselt ekraani keskele.
        """
        # Algkoordinaadid, kus iga segment on MOVE_DISTANCE võrra eelmisest vasakul
        start_positions = [(0, 0), (-MOVE_DISTANCE, 0), (-MOVE_DISTANCE * 2, 0)]
        for pos in start_positions:
            # Lisame iga positsiooni jaoks uue segmendi
            self.add_segment(pos)

    def add_segment(self, position):
        """
        Lisab uue segmendi ussi keha külge antud positsioonil.
        :param position: Tuple (x, y) koordinaatide jaoks, kuhu segment lisada.
        """
        ussitykk = Turtle(shape="square")  # Loome uue kilpkonna ruudukujulisena
        ussitykk.color("white")  # Seadistame värvi valgeks
        ussitykk.penup()  # Tõstame pliiatsi, et jooni ei tekiks liikumisel
        ussitykk.goto(position)  # Liigutame segmendi soovitud positsioonile
        self.segments.append(ussitykk)  # Lisame uue segmendi ussi kehaosade listi

    def extend(self):
        """
        Lisab uue segmendi ussi sabasse.
        Seda meetodit kutsutakse, kui uss sööb toitu.
        """
        # Lisame uue segmendi viimase segmendi positsioonile
        # segments[-1] viitab viimasele elemendile listis
        self.add_segment(self.segments[-1].position())

    def move(self):
        """
        Liigutab ussi edasi.
        Iga kehaosa liigub tema eelneva osa asukohta, et luua liikumise illusioon.
        Ussi pea liigub edasi määratud suunas.
        """
        # Liiguta iga kehaosa tema eelneva osa asukohta
        # Loop käib läbi segmendid tagurpidi (viimasest esimeseni, välja arvatud pea)
        for segment_nr in range(len(self.segments) - 1, 0, -1):
            uus_x = self.segments[
                segment_nr - 1
            ].xcor()  # Võta eelneva segmendi x-koordinaat
            uus_y = self.segments[
                segment_nr - 1
            ].ycor()  # Võta eelneva segmendi y-koordinaat
            self.segments[segment_nr].goto(
                uus_x, uus_y
            )  # Liiguta praegune segment eelneva asukohta

        # Liiguta esimest kehaosa (pead) edasi vastavalt tema praegusele suunale
        self.head.forward(MOVE_DISTANCE)

    # Meetodid ussi suuna muutmiseks
    def up(self):
        """Pöörab ussi pea üles, kui ta ei liigu parajasti alla."""
        # Kontrollime, et uss ei saaks ennast süüa, pöörates 180 kraadi vastupidises suunas
        if self.head.heading() != DOWN:
            self.head.setheading(UP)  # Seab pea suunaks üles

    def down(self):
        """Pöörab ussi pea alla, kui ta ei liigu parajasti üles."""
        if self.head.heading() != UP:
            self.head.setheading(DOWN)  # Seab pea suunaks alla

    def left(self):
        """Pöörab ussi pea vasakule, kui ta ei liigu parajasti paremale."""
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)  # Seab pea suunaks vasakule

    def right(self):
        """Pöörab ussi pea paremale, kui ta ei liigu parajasti vasakule."""
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)  # Seab pea suunaks paremale
