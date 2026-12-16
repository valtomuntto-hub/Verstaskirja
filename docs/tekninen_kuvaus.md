Verstaskirja: tekninen kuvaus
Yleiskuvaus

Verstaskirja on Flaskilla tehty verkkosovellus, jolla huonekalujen kunnostusverstas pitää kirjaa asiakkaista ja heidän töistään. Sovellus toimii selaimessa ja on suunniteltu puhelimelle. Tiedot tallennetaan SQLite-tietokantaan.

Teknologiat
Osa	Teknologia
Ohjelmointikieli	Python 3
Verkkosovelluskehys	Flask
Sivupohjat	Jinja2 (tulee Flaskin mukana)
Tietokanta	SQLite (Pythonin sqlite3-moduuli)
Käyttöliittymä	HTML ja CSS
Ohjelman rakenne
Verstaskirja/
├── README.md
├── Verstaskirja.db            tietokanta 
├── sql/
│   ├── tietokanta.sql         CREATE TABLE -lauseet
│   └── testidata.sql          testiasiakkaat
├── src/
│   ├── app.py                 Flask-sovellus:reitit eri sivuille
│   ├── init_db.py             luo tietokannan 
│   ├── static/
│   │   ├── style.css          ulkoasu
│   │   └── uploads/           ennen ja jälkeen kuville
│   └── templates/
│       ├── index.html             etusivu
│       ├── asiakkaat.html         asiakaslista ja haku
│       ├── asiakas.html           asiakkaan sivu ja hänen työnsä
│       ├── asiakas_uusi.html      uuden asiakkaan lomake
│       ├── asiakas_muokkaa.html   asiakkaan muokkauslomake
│       ├── tyo_uusi.html          uuden työn lomake asiakkaan sivulta
│       ├── tyo_uusi_listasta.html uuden työn lomake työlistalta (asiakas valitaan valikosta)
│       ├── tyo.html               työn sivu, tilan vaihto ja poisto
│       └── tyot.html              työlista tilan mukaan
└── docs/
Tietokannan rakenne

Tietokannan taulut

Tietokannassa on kolme taulua: asiakkaat, tyot ja kuvat.
Yhdellä asiakkaalla voi olla monta työtä, ja yhdessä työssä voi olla monta kuvaa

asiakkaat
Sarake | Tyyppi | Mitä sisältää |
|---|---|---|
| asiakas_id | INTEGER, PK | Asiakkaan oma numero |
| nimi | TEXT, NOT NULL | Asiakkaan nimi, pakollinen |
| sahkoposti | TEXT | Sähköposti, ei pakollinen |
| puhelin | TEXT | Puhelinnumero, ei pakollinen |

tyot
Tänne tallennetaan työt, eli korjattavat huonekalut.

| Sarake | Tyyppi | Mitä sisältää |
|---|---|---|
| tyo_id | INTEGER, PK | Työn oma numero |
| asiakas_id | INTEGER, FK | Kenen asiakkaan työ on |
| kuvaus | TEXT, NOT NULL | Mikä huonekalu, pakollinen |
| hinta | REAL | Arvioitu hinta, voi olla tyhjä |
| aikataulu | TEXT | Milloin työ tehdään |
| muistiinpanot | TEXT | Omat muistiinpanot |
| tila | TEXT, NOT NULL | Työn vaihe |
kuvat

Sarake	Tyyppi	Kuvaus
kuva_id	INTEGER, PK	Tunniste
tyo_id	INTEGER, FK → tyot	Työ, johon kuva kuuluu
tiedostonimi	TEXT, NOT NULL	Tiedoston nimi
tyyppi	TEXT, NOT NULL	"ennen" tai "jälkeen" (CHECK-ehto)

Kuvat-taulu on luotu valmiiksi ennen- ja jälkeen-kuvia varten, mutta toimintoa ei ole vielä toteutettu.

Keskeiset funktiot (src/app.py)
get_db()

Avaa yhteyden tietokantaan ja asettaa row_factory = sqlite3.Row, jolloin rivin kenttiin pääsee käsiksi sarakkeen nimellä. Jokainen reitti avaa yhteyden tällä funktiolla ja sulkee sen lopuksi.

Reitit
Osoite	Metodi	Funktio	Mitä tekee
/	GET	index	Näyttää etusivun
/asiakkaat	GET	asiakkaat	Näyttää asiakaslistan. Jos osoitteessa on hakusana (?haku=), hakee vain asiakkaat, joiden nimessä se esiintyy (LIKE)
/asiakkaat/uusi	GET, POST	uusi_asiakas	GET näyttää lomakkeen. POST tarkistaa nimen ja tallentaa asiakkaan (INSERT)
/asiakkaat/<id>	GET	asiakas	Hakee asiakkaan ja hänen työnsä. Palauttaa 404, jos asiakasta ei ole
/asiakkaat/<id>/muokkaa	GET, POST	asiakas_muokkaa	GET näyttää lomakkeen nykyisillä tiedoilla. POST tarkistaa nimen ja päivittää tiedot (UPDATE)
/asiakkaat/<id>/tyot/uusi	GET, POST	tyo_uusi	GET näyttää lomakkeen. POST tarkistaa kuvauksen ja hinnan ja tallentaa työn asiakkaalle
/tyot/uusi	GET, POST	tyo_uusi_listasta	Sama kuin edellinen, mutta asiakas valitaan valikosta. Tarkistaa, että valittu asiakas on olemassa
/asiakkaat/<id>/tyot/<tyo_id>	GET	tyo	Hakee työn ja asiakkaan nimen (JOIN). Palauttaa 404, jos työtä ei ole
/asiakkaat/<id>/tyot/<tyo_id>/tila	POST	tyo_tila	Tarkistaa, että tila on sallittu (muuten 400), ja päivittää sen (UPDATE)
/asiakkaat/<id>/tyot/<tyo_id>/poista	POST	tyo_poista	Poistaa työn (DELETE) ja palaa asiakkaan sivulle
/tyot	GET	tyot	Näyttää kaikki työt ja asiakkaiden nimet (JOIN). Jos osoitteessa on sallittu tila (?tila=), näyttää vain sen tilan työt
Toimintalogiikka
Lomakkeen käsittely

Kaikki tietoja tallentavat lomakkeet toimivat samalla periaatteella:

GET-pyyntö näyttää lomakkeen.
POST-pyyntö lukee kentät request.form-objektista.
Pakolliset kentät tarkistetaan (strip() poistaa välilyönnit). Jos tiedot ovat virheelliset, lomake näytetään uudelleen virheilmoituksen kanssa.
Tiedot tallennetaan valmistellulla kyselyllä, tehdään commit() ja yhteys suljetaan.
Käyttäjä ohjataan toiselle sivulle redirect()-funktiolla, jotta selaimen päivitys ei lähetä lomaketta uudelleen.
Hinnan käsittely

Tyhjä hinta tallennetaan NULL-arvona. Muuten pilkku vaihdetaan pisteeksi ja arvo muutetaan luvuksi float()-funktiolla. Jos muunnos epäonnistuu (ValueError), käyttäjä saa virheilmoituksen "Hinnan pitää olla luku."

Id:n kulku

Asiakkaan ja työn numero kulkee osoitteessa, esimerkiksi /asiakkaat/2/tyot/5. Flask antaa numerot funktiolle parametreina (<int:id>), ja funktio käyttää niitä SQL-kyselyn kysymysmerkkien arvoina. Sivupohjissa linkit rakennetaan samoista numeroista.

Tilan vaihto

Työn sivulla on viisi tilapainiketta. Jokainen on oma POST-lomakkeensa, joka lähettää tilan piilotetussa kentässä. Palvelin tarkistaa, että tila on yksi sallituista, ennen kuin se päivittää tietokannan. Tietokannan CHECK-ehto estää virheellisen tilan myös tietokannan tasolla.

Tietoturva
Kaikki SQL-kyselyt ovat valmisteltuja kyselyjä (kysymysmerkit), joten SQL-injektio ei onnistu.
Syötteet tarkistetaan palvelimella, vaikka lomakkeissa on myös required-attribuutit, koska selaimen tarkistukset voi ohittaa.
Työn tila ja asiakkaan valinta tarkistetaan palvelimella sallittuja arvoja vasten.
Jinja-sivupohjat muuttavat käyttäjän syötteen tekstiksi, joten syötteeseen kirjoitettu HTML tai JavaScript ei suoritu.
Sovelluksessa ei ole kirjautumista, joten kuka tahansa samassa verkossa voi käyttää sitä.