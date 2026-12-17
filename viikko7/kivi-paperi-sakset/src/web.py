"""Flask-käyttöliittymä kivi-paperi-sakset-pelille."""

import secrets
import uuid

from flask import Flask, jsonify, render_template, request, session

from pelitehdas import luo_peli
from tuomari import Tuomari


app = Flask(__name__)
app.secret_key = secrets.token_hex(32)

# Peliluokka (ja tekoälyn muisti) pysyy palvelimella selainistunnon avaimella.
pelit = {}
pelimuodot = {
    "pelaajat": "a",
    "tekoaly": "b",
    "parempi-tekoaly": "c",
}
siirtojen_nimet = {"k": "Kivi", "p": "Paperi", "s": "Sakset"}


def _pelitila():
    pelitunnus = session.get("pelitunnus")
    return pelit.get(pelitunnus)


def _tilanne_json(pelitila, ekan_siirto=None, tokan_siirto=None, tulos=None):
    tuomari = pelitila["tuomari"]
    return {
        "eka_siirto": siirtojen_nimet.get(ekan_siirto),
        "toka_siirto": siirtojen_nimet.get(tokan_siirto),
        "tulos": tulos,
        "ekan_pisteet": tuomari.ekan_pisteet,
        "tokan_pisteet": tuomari.tokan_pisteet,
        "tasapelit": tuomari.tasapelit,
        "peli_paattynyt": pelitila["peli_paattynyt"],
        "voittaja": pelitila["voittaja"],
        "kierroshistoria": list(reversed(pelitila["kierroshistoria"])),
    }


@app.get("/")
def etusivu():
    return render_template("index.html")


@app.post("/api/uusi-peli")
def uusi_peli():
    data = request.get_json(silent=True) or {}
    pelimuoto = data.get("pelimuoto")
    valinta = pelimuodot.get(pelimuoto)
    if valinta is None:
        return jsonify({"virhe": "Valitse jokin tarjolla olevista pelimuodoista."}), 400

    peli = luo_peli(valinta)
    pelitunnus = str(uuid.uuid4())
    session["pelitunnus"] = pelitunnus
    pelit[pelitunnus] = {
        "peli": peli,
        "tuomari": Tuomari(),
        "pelimuoto": pelimuoto,
        "peli_paattynyt": False,
        "voittaja": None,
        "kierroshistoria": [],
    }
    return jsonify(_tilanne_json(pelit[pelitunnus]))


@app.post("/api/kierros")
def pelaa_kierros():
    pelitila = _pelitila()
    if pelitila is None:
        return jsonify({"virhe": "Aloita ensin uusi peli."}), 400
    if pelitila["peli_paattynyt"]:
        return jsonify({
            **_tilanne_json(pelitila),
            "virhe": "Peli on jo päättynyt. Aloita uusi peli pelataksesi uudelleen.",
        }), 409

    data = request.get_json(silent=True) or {}
    eka = data.get("eka_siirto")
    toka = data.get("toka_siirto")
    if pelitila["pelimuoto"] == "pelaajat" and toka not in ("k", "p", "s"):
        return jsonify({"virhe": "Valitse myös toisen pelaajan siirto."}), 400

    tuomari = pelitila["tuomari"]
    ekan_pisteet_ennen = tuomari.ekan_pisteet
    tokan_pisteet_ennen = tuomari.tokan_pisteet
    tasapelit_ennen = tuomari.tasapelit
    try:
        eka, toka = pelitila["peli"].pelaa_kierros(eka, tuomari, toka)
    except ValueError as virhe:
        return jsonify({"virhe": str(virhe)}), 400

    if tuomari.tasapelit > tasapelit_ennen:
        tulos = "Tasapeli."
    elif tuomari.ekan_pisteet > ekan_pisteet_ennen:
        tulos = "Ensimmäinen pelaaja voitti kierroksen."
    else:
        tulos = "Toinen pelaaja voitti kierroksen."
    kierroksen_tulos = tulos

    pelitila["kierroshistoria"].append({
        "eka_siirto": siirtojen_nimet[eka],
        "toka_siirto": siirtojen_nimet[toka],
        "tulos": kierroksen_tulos,
    })
    pelitila["kierroshistoria"] = pelitila["kierroshistoria"][-5:]

    if (
        tuomari.ekan_pisteet >= 3
        and tuomari.ekan_pisteet - tuomari.tokan_pisteet >= 2
    ):
        pelitila["peli_paattynyt"] = True
        pelitila["voittaja"] = "Ensimmäinen pelaaja"
    elif (
        tuomari.tokan_pisteet >= 3
        and tuomari.tokan_pisteet - tuomari.ekan_pisteet >= 2
    ):
        pelitila["peli_paattynyt"] = True
        pelitila["voittaja"] = (
            "Toinen pelaaja" if pelitila["pelimuoto"] == "pelaajat" else "Tietokone"
        )

    if pelitila["peli_paattynyt"]:
        tulos = f"Peli päättyi! Voittaja: {pelitila['voittaja']}. " \
            f"Lopputulos: {tuomari.ekan_pisteet}–{tuomari.tokan_pisteet}."

    return jsonify(_tilanne_json(pelitila, eka, toka, tulos))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
