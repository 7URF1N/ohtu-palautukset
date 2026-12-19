---
name: ui-testaus
description: 'Testaa kivi-paperi-sakset-sovelluksen web-käyttöliittymä selaimella Playwright MCP:n avulla. Käytä, kun käyttöliittymää muutetaan, sen toimintaa halutaan tarkistaa tai pyydetään testaamaan sovellusta.'
---

# Käyttöliittymän testaus

1. Käynnistä Flask-sovellus komennolla `uv run python src/web.py`, jos se ei ole jo käynnissä.
2. Sovellus toimii osoitteessa `http://127.0.0.1:8000`.
3. Käytä selaimen testaamiseen Playwright MCP -työkaluja.

## Testattavat asiat

- Testaa kaikki kolme pelimuotoa: kaksi pelaajaa, perus-tekoäly ja parannettu tekoäly.
- Pelaa jokaisessa pelimuodossa yksi kokonainen peli.
- Tarkista siirrot, pisteet, tasapelit ja kierroshistoria.
- Tarkista, että peli päättyy vasta, kun toisella osapuolella on vähintään kolme voittoa ja kahden voiton johto.
- Varmista, että tilanteissa 3–2 ja 4–3 peli jatkuu, mutta tilanteessa 5–3 päättyy.
- Tarkista, että päättyneen pelin siirtopainikkeet lukittuvat.
- Tarkista, että uuden pelin aloittaminen nollaa tilanteen.
- Testaa virheellinen syöte, jos käyttöliittymä sen mahdollistaa. Muussa tapauksessa kerro, ettei sitä voitu testata suoraan käyttöliittymästä.

## Raportointi

Raportoi tulokset suomeksi.

Kerro jokaisesta testatusta tilanteesta:
- mitä testattiin
- odotettu tulos
- toteutunut tulos
- onnistuiko testi

Kerro myös mahdolliset virheet ja korjausehdotukset.

Älä muuta projektin tiedostoja testauksen aikana äläkä tee Git-committia tai pushia.
