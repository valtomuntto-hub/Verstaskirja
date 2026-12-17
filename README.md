# Verstaskirja

Verstaskirja on puhelimella käytettävä työkirja huonekalujen kunnostusverstas Ideapinnalle. Sovellukseen kirjataan asiakkaat ja heidän kunnostettavat huonekalunsa. Jokaiselle työlle merkitään hinta-arvio, aikataulu ja tila (arvio, jonossa, työn alla, valmis tai noudettu). Sovelluksesta näkee yhdestä paikasta, mitä töitä on meneillään ja kenelle ne kuuluvat, joten tieto ei ole paperilapuissa tai muistin varassa.

## Toiminnot

- Asiakkaan lisäys ja asiakaslista
- Asiakkaan haku nimellä
- Asiakkaan tietojen muokkaus
- Työn lisäys asiakkaalle: huonekalun kuvaus, hinta-arvio, aikataulu ja muistiinpanot
- Työn lisäys suoraan työlistalta (asiakas valitaan valikosta)
- Työn tilan vaihto yhdellä painalluksella
- Työn poisto
- Työlista tilan mukaan

## Teknologiat

- Python ja Flask
- SQLite (tietokanta Verstaskirja.db)
- HTML ja CSS, käyttöliittymä on suunniteltu puhelimelle

## Asennus

Tarvitset Pythonin (versio 3.10 tai uudempi) ja Gitin.

1. Kloonaa repo ja siirry sen kansioon:

       git clone [repon osoite]
       cd Verstaskirja

2. Luo virtuaaliympäristö ja ota se käyttöön:

       python -m venv venv
       venv\Scripts\activate

   macOS:llä ja Linuxilla jälkimmäinen komento on `source venv/bin/activate`.

3. Asenna Flask:

       pip install flask

4. Luo tietokanta:

       python src/init_db.py

5. Käynnistä sovellus:

       flask --app src/app run

6. Avaa selaimessa http://127.0.0.1:5000

## Käyttö

Yläpalkin linkeistä pääsee työlistaan ja asiakaslistaan.

- **Uusi asiakas:** Avaa Asiakkaat ja paina "+ Uusi asiakas". Nimi on pakollinen.
- **Uusi työ:** Avaa asiakkaan sivu ja paina "+ Uusi työ". Huonekalun kuvaus on pakollinen. Hinta-arvioon voi kirjoittaa pilkun tai pisteen, ja kentän voi jättää tyhjäksi.
- **Tilan vaihto:** Avaa työ ja paina uutta tilaa. Nykyisen tilan painike on vihreä.
- **Työlista:** Avaa Työt ja valitse tila, jonka työt haluat nähdä. Riviä painamalla työ aukeaa.

## Käyttö puhelimella

Sovellus toimii paikallisesti. Puhelimella sitä voi käyttää, kun puhelin ja tietokone ovat samassa wifi-verkossa:

1. Käynnistä sovellus näin:

       flask --app src/app run --host=0.0.0.0

2. Selvitä tietokoneen IP-osoite komennolla `ipconfig` (Windows) tai `ip a` (Linux).
3. Avaa puhelimen selaimessa osoite http://[tietokoneen IP]:5000

Käyttöliittymän luonnos: docs/kuvat/puhelinnakyma.png

## Tietoturva-arvio

- Kaikki tietokantakyselyt ovat valmisteltuja kyselyjä, joten SQL-injektio ei onnistu.
- Syötteet tarkistetaan palvelimella: asiakkaan nimi ja työn kuvaus ovat pakollisia, ja hinnan pitää olla luku.
- Työn tilaksi hyväksytään vain sallitut arvot. Tietokannassa on lisäksi CHECK-ehdot ja vierasavaimet.
- Flask-sivupohjat (Jinja) muuttavat käyttäjän syötteen tekstiksi, joten syötteeseen kirjoitettu HTML tai JavaScript ei suoritu.
- Tietokantatiedosto ei ole GitHubissa (.gitignore).
- Sovelluksessa ei ole kirjautumista, joten kuka tahansa samassa verkossa voi käyttää sitä. Kirjautuminen salasanoineen (hashattuna) olisi ensimmäinen parannus, jos sovellus otettaisiin oikeaan käyttöön.

## Tekoälyn käyttö

Käytin Claudea (Anthropic):
- suunnitteluvaiheessa
- puhelinnäkymän luonnoksessa
- etusivun ulkoasun (CSS) tekemisessä
- app.py:n reitityksen ymmärtämisessä
- README:n ja teknisen kuvauksen kirjoittamisessa ja muotoilussa