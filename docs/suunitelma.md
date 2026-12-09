Toimintalogiikka



Idea

Verstaskirja on puhelimella käytettävä työkirja (Kanban) huonekalujen kunnostusverstaalle Ideapinta yritykselle. Sovellukseen kirjataan asiakkaat ja heidän kunnostettavat huonekalunsa, ja jokaiselle työlle merkitään tila (arvio, jonossa, työn alla, valmis, noudettu) ja hinta-arvio. Sovelluksesta näkee yhdestä paikasta, mitä töitä on meneillään ja kenelle ne kuuluvat. Tieto ei ole silloin paperilapuissa tai muistin varassa.

 Tekniikka

Python (Flask-verkkosovelluskehys), HTML/CSS ja SQL (SQLite). Sovellus toimii selaimessa ja on suunniteltu puhelimelle. En ole käyttänyt Flaskia aiemmin, joten opettelen sen projektin aikana.

Tietovarasto

SQLite-tietokanta verstaskirja.db, jossa on taulut asiakkaille, töille ja tuntikirjauksille. Tiedoilla on selkeät suhteet (asiakas → työt → tunnit). Tietokanta pitää tiedon eheänä vierasavaimilla ja CHECK-ehdoilla, ja tiedot säilyvät uudelleenkäynnistyksen jälkeen. Tiedosto tai localStorage ei sovi, koska tietoja pitää hakea ja yhdistää ja koska sovellusta voi käyttää useammasta laitteesta ja paikasta.

 

Toiminnot
 Asiakkaan lisäys ja asiakaslista Must
 Työn lisäys asiakkaalle (kuvaus, hinta-arvio, aikataulu, muistiinpanot)  Must 
 Työn tilan vaihto Must 
 Työlista tilan mukaan Must 
 Muokkaus ja poisto  Should 
 Tuntien kirjaus työlle Should 
 Haku  Could 
Käyttäjätarinat
1.	Verstaan pitäjänä haluan lisätä uuden asiakkaan nimen ja yhteystiedot, jotta löydän ne myöhemmin.
2.	Verstaan pitäjänä haluan kirjata asiakkaalle uuden työn (huonekalu, mitä tehdään, hinta-arvio, aikataulu), jotta tiedän mitä on sovittu.
3.	Verstaan pitäjänä haluan vaihtaa työn tilaa yhdellä painalluksella puhelimella, jotta tilanne on aina ajan tasalla.
4.	Verstaan pitäjänä haluan nähdä asiakkaan kaikki työt ja niiden tilat yhdeltä sivulta, jotta voin vastata asiakkaan kysymyksiin.
5.	Verstaan pitäjänä haluan kirjata työhön käytetyt tunnit, jotta voin laskuttaa oikein.
6.	Verstaan pitäjänä haluan ottaa puhelimella kuvan huonekalusta ennen ja jälkeen kunnostuksen, jotta voidaan näyttää asiakkaalle, mitä työssä tehtiin.



Asiakkaan lisäys
1.	Käyttäjä avaa asiakaslistan (/clients) ja painaa "+ Uusi asiakas".
2.	Käyttäjä täyttää lomakkeen (/clients/new). Nimi on pakollinen.
3.	Jos nimi on tyhjä, lomake näytetään uudelleen virheilmoituksen kanssa.
4.	Muuten asiakas tallennetaan tauluun clients valmistellulla SQL-kyselyllä, ja käyttäjä ohjataan asiakaslistaan.
 Työn lisäys
1.	Käyttäjä avaa asiakkaan sivun (/clients/<id>) ja painaa "+ Uusi työ".
2.	Lomakkeella annetaan huonekalun kuvaus (pakollinen), hinta-arvio, aikataulu ja muistiinpanot.
3.	Hinta-arviosta pilkku muutetaan pisteeksi, ja tyhjä hinta tallennetaan NULL-arvona. Jos hinta ei ole luku, näytetään virhe.
4.	Työ tallennetaan tauluun tasks tilassa "arvio", ja käyttäjä palaa asiakkaan sivulle.
Tilan vaihto
1.	Käyttäjä avaa työn sivun (/tasks/<id>). Sivulla näkyy viisi tilapainiketta, ja nykyisen tilan painike on vihreä eikä sitä voi painaa.
2.	Kun käyttäjä painaa painiketta, uusi tila lähetetään palvelimelle (POST /tasks/<id>/status).
3.	Palvelin tarkistaa, että tila on sallittu, ja palauttaa muuten virheen 400. Sitten se päivittää tilan ja ohjaa käyttäjän takaisin työn sivulle.
Työlista tilan mukaan
1.	Käyttäjä avaa työlistan (/tasks). Sivulla on tilapainikkeet: kaikki, arvio, jonossa, työn alla, valmis ja noudettu.
2.	Kun käyttäjä valitsee painikkeen, tila lisätään osoitteeseen (/tasks?status=työn alla).
3.	Palvelin tarkistaa, että tila on sallittu, ja näyttää muuten kaikki työt. Se hakee työt tilan mukaan ja liittää niihin asiakkaan nimen (JOIN clients).
4.	Listassa näkyy jokaisen työn kuvaus, asiakkaan nimi ja tila. Rivin painallus avaa työn sivun. Jos töitä ei ole, listassa lukee "Ei töitä tässä tilassa."
 Ennen- ja jälkeen-kuvat
1.	Työn sivulla (/tasks/<id>) on lomake, jossa valitaan "ennen" tai "jälkeen" ja kuvatiedosto. Puhelimella kuvan voi ottaa kameralla tai valita galleriasta.
2.	Lomake lähetetään osoitteeseen POST /tasks/<id>/photos, ja sen enctype on "multipart/form-data".
3.	Palvelin tarkistaa, että tyyppi on "ennen" tai "jälkeen", tiedostopääte on sallittu (jpg, jpeg, png, webp) ja tiedosto on alle 5 Mt. Muuten näytetään virhe.
4.	Palvelin antaa tiedostolle uuden satunnaisen nimen eikä käytä käyttäjän antamaa tiedostonimeä. Tiedosto tallennetaan kansioon static/uploads/.
5.	Tiedoston nimi ja tyyppi tallennetaan tauluun task_photos, ja käyttäjä palaa työn sivulle.
6.	Työn sivu hakee työn kuvat ja näyttää ne kahdessa ryhmässä, "Ennen" ja "Jälkeen". Jos kuvia ei ole, sivulla lukee "Ei kuvia vielä."
Tietokannan rakenne
 Clients: asiakkaat
Sarake	Tyyppi	Kuvaus
id	INTEGER, PK	Tunniste
name	TEXT, NOT NULL	Asiakkaan nimi (pakollinen)
 Tasks: työt
Sarake	Tyyppi	Kuvaus
id	INTEGER, PK	Tunniste
client_id	INTEGER, FK → clients.id	Asiakas, jolle työ kuuluu
description	TEXT, NOT NULL	Huonekalun kuvaus (pakollinen)
price	REAL	Hinta-arvio, voi olla NULL
schedule	TEXT	Aikataulu
notes	TEXT	Muistiinpanot
status	TEXT, NOT NULL	Tila, oletuksena "arvio"
Sallitut tilat ovat arvio, jonossa, työn alla, valmis ja noudettu.
Task_photos: ennen- ja jälkeen-kuvat
Sarake	Tyyppi	Kuvaus
id	INTEGER, PK	Tunniste
task_id	INTEGER, FK → tasks.id	Työ, johon kuva kuuluu
filename	TEXT, NOT NULL	Palvelimen antama satunnainen tiedostonimi
type	TEXT, NOT NULL	"ennen" tai "jälkeen"
Kuvatiedostot ovat kansiossa static/uploads/. Tietokantaan tallennetaan vain niiden nimet.

Käyttöliittymän kuvaus
Sovelluksessa on kuusi näkymää.
Asiakaslista (/clients): Sivulla on lista asiakkaiden nimistä ja painike "+ Uusi asiakas". Nimen painallus avaa asiakkaan sivun.
Uusi asiakas (/clients/new): Lomakkeessa on nimikenttä ja tallennuspainike. Jos nimi puuttuu, lomake näytetään uudelleen virheilmoituksen kanssa.
Asiakkaan sivu (/clients/<id>): Sivulla näkyy asiakkaan nimi ja painike "+ Uusi työ".
Uusi työ: Lomakkeessa on kentät huonekalun kuvaukselle, hinta-arviolle, aikataululle ja muistiinpanoille.
Työlista (/tasks): Sivun yläosassa on tilapainikkeet kaikki, arvio, jonossa, työn alla, valmis ja noudettu. Niiden alla on lista töistä, ja jokaisella rivillä näkyy työn kuvaus, asiakkaan nimi ja tila. Rivin painallus avaa työn sivun. Jos valitussa tilassa ei ole töitä, sivulla lukee "Ei töitä tässä tilassa."
Työn sivu (/tasks/<id>): Ylhäällä ovat työn tiedot ja viisi tilapainiketta. Nykyisen tilan painike on vihreä, eikä sitä voi painaa. Seuraavaksi tulee kuvien lähetyslomake, jossa valitaan "ennen" tai "jälkeen" ja kuvatiedosto. Puhelimella kuvan voi ottaa kameralla tai valita galleriasta. Lomakkeen alla kuvat näytetään kahdessa ryhmässä, "Ennen" ja "Jälkeen". Jos kuvia ei ole, sivulla lukee "Ei kuvia
 	
Backlog
Valmistelu (3,5 h)
1.	Flask-projektin pohja ja kansiorakenne (1 h)
2.	schema.sql ja tietokannan luonti (1 h)
3.	Pohjasivu (layout.html) ja navigointi (1,5 h)
Asiakkaan lisäys (3 h)
4. Asiakaslista /clients (1 h)
5. Uusi asiakas -lomake ja tallennus tauluun clients (1,5 h)
6. Nimen tarkistus ja virheilmoitus (0,5 h)
Työn lisäys (3,5 h)
7. Asiakkaan sivu /clients/<id> (1 h)
8. Uusi työ -lomake ja tallennus tauluun tasks (1,5 h)
9. Hinnan käsittely: pilkku pisteeksi, tyhjä NULL ja virhe, jos hinta ei ole luku (1 h)
Tilan vaihto (3 h)
10. Työn sivu /tasks/<id> (1 h)
11. Tilapainikkeet ja nykyisen tilan vihreä painike (1 h)
12. POST /tasks/<id>/status ja tilan tarkistus (1 h)
Työlista tilan mukaan (3 h)
13. Työlista /tasks ja asiakkaan nimi JOINilla (1,5 h)
14. Tilasuodatus ?status= ja tilan tarkistus (1 h)
15. Ilmoitus "Ei töitä tässä tilassa." (0,5 h)
Ennen- ja jälkeen-kuvat, Should (5,5 h)
16. Kuvalomake työn sivulle (1 h)
17. POST /tasks/<id>/photos: tyypin, tiedostopäätteen ja koon tarkistus (2 h)
18. Satunnainen tiedostonimi ja tallennus kansioon static/uploads/ (1 h)
19. Tallennus tauluun task_photos ja kuvien näyttäminen ryhmissä "Ennen" ja "Jälkeen" (1,5 h)
Viimeistely (5 h)
20. Ulkoasu ja puhelinnäkymä (2 h)
21. Testaus (2 h)
22. Dokumentaation viimeistely (1 h)
Yhteensä 26,5 h

