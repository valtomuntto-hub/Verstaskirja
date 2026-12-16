import sqlite3
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

DB = Path(__file__).parent.parent / "Verstaskirja.db"


def get_db():
    connection = sqlite3.connect(DB)
    connection.row_factory = sqlite3.Row
    return connection


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/asiakkaat")
def asiakkaat():
    haku = request.args.get("haku", "")
    yhteys = get_db()
    if haku:
        rows = yhteys.execute(
            "SELECT * FROM asiakkaat WHERE nimi LIKE ?", (f"%{haku}%",)
        ).fetchall()
    else:
        rows = yhteys.execute("SELECT * FROM asiakkaat").fetchall()
    yhteys.close()
    return render_template("asiakkaat.html", asiakkaat=rows, haku=haku)


@app.route("/asiakkaat/uusi", methods=["GET", "POST"])
def uusi_asiakas():
    if request.method == "POST":
        nimi = request.form["nimi"].strip()
        puhelin = request.form["puhelin"] or None
        sahkoposti = request.form["sahkoposti"] or None

        if nimi == "":
            return render_template("asiakas_uusi.html", virhe="Nimi on pakollinen kenttä.")

        yhteys = get_db()
        yhteys.execute(
            "INSERT INTO asiakkaat (nimi, puhelin, sahkoposti) VALUES (?, ?, ?)",
            (nimi, puhelin, sahkoposti),
        )
        yhteys.commit()
        yhteys.close()
        return redirect(url_for("asiakkaat"))

    return render_template("asiakas_uusi.html")

@app.route("/asiakkaat/<int:id>")
def asiakas(id):
    yhteys = get_db()
    asiakas = yhteys.execute(
        "SELECT * FROM asiakkaat WHERE asiakas_id = ?", (id,)
    ).fetchone()
    tyot = yhteys.execute(
        "SELECT * FROM tyot WHERE asiakas_id = ?", (id,)
    ).fetchall()
    yhteys.close()

    if asiakas is None:
        return "Asiakasta ei löytynyt", 404

    return render_template("asiakas.html", asiakas=asiakas, tyot=tyot)

@app.route("/asiakkaat/<int:id>/tyot/uusi", methods=["GET", "POST"])
def tyo_uusi(id):
    if request.method == "POST":
        kuvaus = request.form["kuvaus"].strip()
        hinta = request.form["hinta"].strip()
        aikataulu = request.form["aikataulu"] or None
        muistiinpanot = request.form["muistiinpanot"] or None

        if kuvaus == "":
            return render_template("tyo_uusi.html", id=id, virhe="Kuvaus on pakollinen.")

        if hinta == "":
            hinta = None
        else:
            try:
                hinta = float(hinta.replace(",", "."))
            except ValueError:
                return render_template("tyo_uusi.html", id=id, virhe="Hinnan pitää olla luku.")

        yhteys = get_db()
        yhteys.execute(
            "INSERT INTO tyot (asiakas_id, kuvaus, hinta, aikataulu, muistiinpanot) VALUES (?, ?, ?, ?, ?)",
            (id, kuvaus, hinta, aikataulu, muistiinpanot),
        )
        yhteys.commit()
        yhteys.close()
        return redirect(url_for("asiakas", id=id))

    return render_template("tyo_uusi.html", id=id)
@app.route("/asiakkaat/<int:id>/tyot/<int:tyo_id>")
def tyo(id, tyo_id):
    yhteys = get_db()
    tyo = yhteys.execute(
        "select tyot.*, asiakkaat.nimi from tyot "
        "join asiakkaat on tyot.asiakas_id = asiakkaat.asiakas_id "
        "where tyot.tyo_id = ? and tyot.asiakas_id = ?", (tyo_id, id)
    ).fetchone()
    yhteys.close()

    if tyo is None:
        return "Työtä ei löytynyt", 404

    return render_template("tyo.html", tyo=tyo)
@app.route("/asiakkaat/<int:id>/tyot/<int:tyo_id>/tila", methods=["POST"])
def tyo_tila(id, tyo_id):
    uusi_tila = request.form.get("tila")
    if uusi_tila not in ["arvio", "jonossa", "työn alla", "valmis", "noudettu"]:
        return "Virheellinen tila", 400

    yhteys = get_db()
    yhteys.execute(
        "UPDATE tyot SET tila = ? WHERE tyo_id = ? AND asiakas_id = ?",
        (uusi_tila, tyo_id, id),
    )
    yhteys.commit()
    yhteys.close()

    return redirect(url_for("tyo", id=id, tyo_id=tyo_id))
@app.route("/tyot")
def tyot():
    tila = request.args.get("tila", "")
    if tila not in ["arvio", "jonossa", "työn alla", "valmis", "noudettu"]:
        tila = ""

    yhteys = get_db()
    if tila:
        rows = yhteys.execute(
            "SELECT tyot.*, asiakkaat.nimi FROM tyot "
            "JOIN asiakkaat ON tyot.asiakas_id = asiakkaat.asiakas_id "
            "WHERE tyot.tila = ?", (tila,)
        ).fetchall()
    else:
        rows = yhteys.execute(
            "SELECT tyot.*, asiakkaat.nimi FROM tyot "
            "JOIN asiakkaat ON tyot.asiakas_id = asiakkaat.asiakas_id"
        ).fetchall()
    yhteys.close()

    return render_template("tyot.html", tyot=rows, tila=tila)
@app.route("/asiakkaat/<int:id>/tyot/<int:tyo_id>/poista", methods=["POST"])
def tyo_poista(id, tyo_id):
    yhteys = get_db()
    yhteys.execute(
        "DELETE FROM tyot WHERE tyo_id = ? AND asiakas_id = ?", (tyo_id, id)
    )
    yhteys.commit()
    yhteys.close()
    return redirect(url_for("asiakas", id=id))
@app.route("/asiakkaat/<int:id>/muokkaa", methods=["GET", "POST"])
def asiakas_muokkaa(id):
    yhteys = get_db()
    asiakas = yhteys.execute(
        "SELECT * FROM asiakkaat WHERE asiakas_id = ?", (id,)
    ).fetchone()

    if asiakas is None:
        yhteys.close()
        return "Asiakasta ei löytynyt", 404

    if request.method == "POST":
        nimi = request.form["nimi"].strip()
        puhelin = request.form["puhelin"] or None
        sahkoposti = request.form["sahkoposti"] or None

        if nimi == "":
            yhteys.close()
            return render_template("asiakas_muokkaa.html", asiakas=asiakas, virhe="Nimi on pakollinen kenttä.")

        yhteys.execute(
            "UPDATE asiakkaat SET nimi = ?, puhelin = ?, sahkoposti = ? WHERE asiakas_id = ?",
            (nimi, puhelin, sahkoposti, id),
        )
        yhteys.commit()
        yhteys.close()
        return redirect(url_for("asiakas", id=id))

    yhteys.close()
    return render_template("asiakas_muokkaa.html", asiakas=asiakas)
@app.route("/tyot/uusi", methods=["GET", "POST"])
def tyo_uusi_listasta():
    yhteys = get_db()
    asiakkaat = yhteys.execute(
        "SELECT asiakas_id, nimi FROM asiakkaat ORDER BY nimi"
    ).fetchall()

    if request.method == "POST":
        asiakas_id = request.form.get("asiakas_id", "")
        kuvaus = request.form["kuvaus"].strip()
        hinta = request.form["hinta"].strip()
        aikataulu = request.form["aikataulu"] or None
        muistiinpanot = request.form["muistiinpanot"] or None

        # tarkistetaan, että valittu asiakas on olemassa
        asiakas = None
        if asiakas_id.isdigit():
            asiakas = yhteys.execute(
                "SELECT asiakas_id FROM asiakkaat WHERE asiakas_id = ?", (int(asiakas_id),)
            ).fetchone()
        if asiakas is None:
            yhteys.close()
            return render_template("tyo_uusi_listasta.html", asiakkaat=asiakkaat, virhe="Valitse asiakas.")

        if kuvaus == "":
            yhteys.close()
            return render_template("tyo_uusi_listasta.html", asiakkaat=asiakkaat, virhe="Kuvaus on pakollinen.")

        if hinta == "":
            hinta = None
        else:
            try:
                hinta = float(hinta.replace(",", "."))
            except ValueError:
                yhteys.close()
                return render_template("tyo_uusi_listasta.html", asiakkaat=asiakkaat, virhe="Hinnan pitää olla luku.")

        yhteys.execute(
            "INSERT INTO tyot (asiakas_id, kuvaus, hinta, aikataulu, muistiinpanot) VALUES (?, ?, ?, ?, ?)",
            (asiakas["asiakas_id"], kuvaus, hinta, aikataulu, muistiinpanot),
        )
        yhteys.commit()
        yhteys.close()
        return redirect(url_for("tyot"))

    yhteys.close()
    return render_template("tyo_uusi_listasta.html", asiakkaat=asiakkaat)