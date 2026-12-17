# Web-käyttöliittymän Robot Framework -testit

Testit ohjaavat oikeaa Chrome- tai Edge-selainta SeleniumLibraryn avulla. Flask-palvelin käynnistetään automaattisesti ennen testejä ja pysäytetään niiden jälkeen; se käyttää projektin normaalia porttia 8000. Varmista, ettei portissa 8000 ole muuta palvelua käynnissä.

## Vaatimukset

- Python 3.14 tai uudempi ja `uv`
- Asennettu Google Chrome tai Microsoft Edge

Selenium Manager hakee tarvittaessa selaimen kanssa yhteensopivan ajurin automaattisesti. Ajuria ei tarvitse asentaa erikseen. Testit käyttävät oletuksena Chromea. Edgellä testaus onnistuu komennolla `uv run robot --variable BROWSER:edge tests/robot/web_ui.robot`.

## Asennus ja suoritus

Asenna riippuvuudet ja päivitä lukitustiedosto:

```powershell
uv sync --dev
```

Suorita kaikki web-käyttöliittymätestit projektin juurihakemistosta:

```powershell
uv run robot --outputdir test-results tests/robot/web_ui.robot
```

Testiraportit tallentuvat `test-results`-hakemistoon. Halutessasi voit käynnistää palvelimen myös itse komennolla `uv run python src/web.py` ja ajaa Robot-komennon erillisessä PowerShell-ikkunassa; automaattinen käynnistys on kuitenkin tavallinen suoritustapa.
