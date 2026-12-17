 Oppimispäiväkirja

Ti 8.12.

Tunnit: 6

Mitä tein: Suunnitelman, tiedostorakenteen ja tietokannan.

Mitä opin: Jakamaan toiminnot tehtäviksi ja arvioimaan niille tunnit.

Ongelmat ja ratkaisut:
- VS Codesta puuttui GitHub-laajennus, joten en saanut yhteyttä GitHubiin. Asensin laajennuksen ja yhdistin kansion repoon.
- Tietokantaa ei voinut avata VS Codessa. Asensin SQLite Viewer -laajennuksen.

 Ke 9.12.

Tunnit: 5

Mitä tein: Päivitin suunnitelman ja siirsin sen docs-kansioon. Tein Flask-pohjan, testidatan, asiakaslistan ja haun asiakkaan nimellä. Aloitin asiakkaan lisäyslomakkeen.

Mitä opin: Miten Flaskissa reitti, funktio ja sivupohja toimivat yhdessä. Miten GET-lomakkeen arvo luetaan request.argsista.

Ongelmat ja ratkaisut:
- Python ei käynnistynyt komennolla python. Käytin komentoa py.
- Sivu antoi virheen TemplateNotFound, koska HTML-tiedosto oli väärän niminen. app.py etsi tiedostoa asiakkaat.html, mutta tiedoston nimi oli clients.html. Nimesin tiedoston uudelleen.
- Haku ei toiminut kirjoitusvirheen takia. Korjasin sen.

## To 10.12.

Tunnit: 5,5

Mitä tein: Asiakkaan lisäyksen ja nimen tarkistuksen, asiakkaan sivun, navigaatiolinkit sekä työn lisäyksen ja hinnan tarkistuksen.

Mitä opin: POST-lomakkeen ja request.formin käytön sekä reitin, jossa on muuttuja osoitteessa (/asiakkaat/<int:id>). Opin myös muuttamaan hinnan luvuksi try/exceptillä.

Ongelmat ja ratkaisut:
- Asiakkaan sivu antoi virheen, koska SQL-kyselyssä oli sarake id, vaikka sarakkeen nimi on asiakas_id. Korjasin sarakkeen nimen.
- Asiakaslista antoi BuildError-virheen, koska linkin url_for viittasi funktioon, jota ei vielä ollut. Tein reitin ensin.

## Pe 11.12.

Tunnit: 5

Mitä tein: Työn sivun, tilan vaihdon ja työlistan tilan mukaan. Lisäsin Työt-linkin kaikkien sivujen yläpalkkiin.

Mitä opin: Tekemään Jinjan for-silmukalla useita painikkeita ja linkkejä samasta listasta.

Ongelmat ja ratkaisut:
- Silmukasta puuttui endfor, joten sivu ei latautunut. Lisäsin sen.
- Tilan vaihto ei toiminut, koska sallittujen tilojen lista oli eri kuin tietokannassa. Vaihdoin listaan samat tilat.

Ti 15.12.

Tunnit: 5

Mitä tein: Tein sovellukselle ulkoasun style.css-tiedostoon puhelinnäkymän mukaan ja muutin asiakas- ja työlistat laatikoiksi. Tein etusivun, työn poiston ja asiakkaan muokkauksen.

Mitä opin: Miten display: flex asettaa elementit samalle riville.

Ongelmat ja ratkaisut:
- Tallenna-painike oli näkymätön, koska väriarvosta puuttui #-merkki. Korjasin värin.
- Yläpalkin linkit olivat allekkain, koska header- ja header a -säännöt olivat samassa säännössä. Jaoin ne kahdeksi.

## Ke 16.12.

Tunnit: 5,5

Mitä tein: Lisäsin mahdollisuuden lisätä työ suoraan työlistalta. Kirjoitin README:n ja teknisen kuvauksen. Päivitin testiasiakkaat.

Mitä opin: Tekemään markdown-tiedostoja.

Ongelmat ja ratkaisut:
- Vanhoja testiasiakkaita ei voinut poistaa sovelluksesta, koska siinä ei ole asiakkaan poistoa. Poistin ne SQL-komennolla terminaalissa.

## Yhteenveto

Tunnit yhteensä: 32 h

Tein Verstaskirjan, joka on puhelimella käytettävä verkkosovellus huonekalujen kunnostusverstaalle. Sovelluksella voi lisätä asiakkaita, kirjata heille töitä ja seurata töiden tilaa. Tein sen Pythonilla ja Flaskilla, ja tiedot tallennetaan SQLite-tietokantaan.

Kaikki tärkeimmät toiminnot toimivat: asiakkaiden lisäys, haku ja muokkaus sekä töiden lisäys, tilan vaihto ja poisto. Kesken jäivät ennen- ja jälkeen-kuvat, asiakkaan poisto, työn muokkaus ja kirjautuminen.

Suurin osa ongelmista johtui pienistä virheistä, kuten väärästä tiedoston tai sarakkeen nimestä tai puuttuvasta merkistä. Vaikeinta oli ymmärtää reititys: miten @app.route yhdistää osoitteen funktioon ja miten osoitteessa olevat numerot, esimerkiksi /asiakkaat/2/tyot/5, välittyvät funktiolle. Projektin aikana opin, miten Flask, Jinja-sivupohjat ja SQLite toimivat yhdessä ja miten lomakkeiden tiedot tarkistetaan palvelimella.

# Tekoälyn käyttö

Käytin Claudea (Anthropic):
- suunnitteluvaiheessa
- puhelinnäkymän luonnoksessa
- etusivun ulkoasun (CSS) tekemisessä
- app.py:n reitityksen ymmärtämisessä
- README:n ja teknisen kuvauksen kirjoittamisessa ja muotoilussa
