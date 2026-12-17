import sqlite3

yhteys = sqlite3.connect("Verstaskirja.db")
with open ("sql/tietokanta.sql", encoding="utf-8") as tiedosto:
    yhteys.executescript(tiedosto.read())
with open ("sql/testidata.sql", encoding="utf-8") as tiedosto:
    yhteys.executescript(tiedosto.read())
    yhteys.close()
    print("Tietokanta luotu")