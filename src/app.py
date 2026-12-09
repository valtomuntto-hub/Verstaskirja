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
    hakua = request.args.get("haku", "")
    yhteys = get_db()
    if hakua:
        rows = yhteys.execute("SELECT * FROM asiakkaat WHERE nimi LIKE ?", (f"%{hakua}%",)).fetchall()
    else:
        rows = yhteys.execute("SELECT * FROM asiakkaat").fetchall()
    return render_template("asiakkaat.html", asiakkaat=rows, haku=hakua)