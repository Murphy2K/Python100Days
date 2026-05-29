# Python 100 Days of Code – Kursuseharjutused

Selles kaustas on minu lahendused ja harjutused **"100 Days of Code: The Complete Python Pro Bootcamp"** (Dr. Angela Yu) kursuselt.

> ⚠️ **Märkus:** Need on kursuse käigus tehtud poolikud/õppe-eesmärgil kirjutatud harjutused. Paljud skriptid on lihtsad ega pruugi olla tootmiskõlblikud.

## Kursuse link

[100 Days of Code: The Complete Python Pro Bootcamp – Udemy](https://www.udemy.com/share/103IHM3@581OW3LyEIkAtNwXm8buB0EaLh6Wh7FKh1g4n4y5Y_V0UxIYPjkaZraPkWfemMP7Xg==/)

## Kaustade struktuur

| Kaust | Päevad | Sisu |
|---|---|---|
| `01-03_Põhitõed/` | 1–3 | Muutujad, sisend/väljund, BMI, juhulaused |
| `04_Juhuslikkus/` | 4 | `random` moodul, kivi-paber-käärid |
| `05_Tsüklid_ja_Paroolid/` | 5 | `for`-tsüklid, FizzBuzz, parooligeneraator |
| `06_Funktsioonid_While/` | 6 | Funktsioonid, `while`-tsüklid, Hurdle |
| `07_Hangman/` | 7 | Hangmani mäng (mitu versiooni) |
| `08_Caesar_Cipher/` | 8 | Caesari šiffer, kalkulaatorid |
| `10-13_Väiksemad/` | 10, 13 | Liigaasta, paaris/paaritu |
| `11_BlackJack/` | 11 | BlackJacki mäng |
| `12_Arvamismäng/` | 12 | Arvu äraarvamise mäng |
| `14_Kõrgem-Madal/` | 14 | Instagrami jälgijate mäng |
| `15_Kohvimasin/` | 15 | Kohvimasina simulaator |
| `16_OOP_Kohvimasin/` | 16 | OOP-kohvimasin |
| `17_Viktoriin/` | 17 | Viktoriinimäng (kaks versiooni) |
| `18-19_Turtle/` | 18–19 | Turtle graafika ja võidusõit |
| `20_Madu/` | 20 | Snake'i mäng |
| `Muu/` | – | Abistavad/testimise skriptid |

## Üldine seadistamine

Igas alamkaustas saab virtuaalkeskkonna luua ja skripti käivitada:

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt  # kui on
python <failinimi>.py
```

Enamik harjutusi kasutab ainult Pythoni standardteeke. Erandiks on `18-19_Turtle/`, mis vajab `colorgram.py` paketti (vt selle kausta README-d).
