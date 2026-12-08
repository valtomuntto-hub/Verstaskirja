Verstaskirja

Verstaskirja on puhelimella käytettävä työkirja huonekalujen kunnostusverstaalle Ideapinta. Sovellukseen kirjataan asiakkaat ja heidän kunnostettavat huonekalunsa. Jokaiselle työlle merkitään hinta-arvio, aikataulu ja tila (arvio, jonossa, työn alla, valmis tai noudettu). Sovelluksesta näkee yhdestä paikasta, mitä töitä on meneillään ja kenelle ne kuuluvat, joten tieto ei ole paperilapuissa tai muistin varassa.

Toiminnot
Asiakkaan lisäys ja asiakaslista
Työn lisäys asiakkaalle: huonekalun kuvaus, hinta-arvio, aikataulu ja muistiinpanot
Työn tilan vaihto yhdellä painalluksella
Työlista tilan mukaan
[Täydennä Should-toiminnot, jotka ehdit tehdä.]
Teknologiat
Python ja Flask
SQLite (tietokanta verstaskirja.db)
HTML ja CSS, käyttöliittymä on suunniteltu puhelimelle
Asennus

Tarvitset Pythonin (versio 3.10 tai uudempi) ja Gitin.

Kloonaa repo ja siirry sen kansioon:
git clone [repon osoite]
cd harjoitusprojekti
Luo virtuaaliympäristö ja ota se käyttöön:
python -m venv venv
venv\Scripts\activate

macOS:llä ja Linuxilla jälkimmäinen komento on source venv/bin/activate.

Asenna Flask:
pip install flask
Luo tietokanta:
python -c "import sqlite3; sqlite3.connect('verstaskirja.db').executescript(open('sql/tietokanta.sql', encoding='utf-8').read())"
Käynnistä sovellus:
flask --app src/app run
Avaa selaimessa http://127.0.0.1:5000
Käyttö

Yläpalkin linkeistä pääsee työlistaan ja asiakaslistaan.

Uusi asiakas: Avaa Asiakkaat ja paina "+ Uusi asiakas". Nimi on pakollinen.
Uusi työ: Avaa asiakkaan sivu ja paina "+ Uusi työ". Huonekalun kuvaus on pakollinen. Hinta-arvioon voi kirjoittaa pilkun tai pisteen, ja kentän voi jättää tyhjäksi.
Tilan vaihto: Avaa työ ja paina uutta tilaa. Nykyisen tilan painike on vihreä.
Työlista: Avaa Työt ja valitse tila, jonka työt haluat nähdä. Riviä painamalla työ aukeaa.
Käyttö puhelimella

Sovellus toimii paikallisesti. Puhelimella sitä voi käyttää samassa wifi-verkossa:


Käyttöliittymän luonnos: docs/kuvat/puhelinnakyma.png

[]

Tietoturva-arvio
Kaikki tietokantakyselyt ovat valmisteltuja kyselyjä, joten SQL-injektio ei onnistu.
Syötteet tarkistetaan palvelimella: asiakkaan nimi ja työn kuvaus ovat pakollisia, ja hinnan pitää olla luku.
Työn tilaksi hyväksytään vain sallitut arvot. Tietokannassa on lisäksi CHECK-ehdot ja vierasavaimet.
Flask-sivupohjat (Jinja) muuttavat käyttäjän syötteen tekstiksi, joten syötteeseen kirjoitettu HTML tai JavaScript ei suoritu.
Tietokantatiedosto ja .env-tiedosto eivät ole GitHubissa (.gitignore).
Sovelluksessa ei ole kirjautumista, joten kuka tahansa samassa verkossa voi käyttää sitä. Kirjautuminen salasanoineen (hashattuna) olisi ensimmäinen parannus, jos sovellus otettaisiin oikeaan käyttöön.
Tekoälyn käyttö

Käytin Claudea (Anthropic) 
- Suunnitteluvaiheessa
- Puhelinäkymän luonnoksessa



