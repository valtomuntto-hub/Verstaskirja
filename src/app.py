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

    return render_template("asiakas.html", asiakas=asiakas)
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