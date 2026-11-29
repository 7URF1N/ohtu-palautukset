# Viikko 5 – Tehtävä 6: Good vibe with warehouses

## 1. Päätyikö agentti toimivaan ja hyvään ratkaisuun?

OpenCoden Build-agentti toteutti Ohtuvarasto-sovellukselle Flask-pohjaisen web-käyttöliittymän. Sovelluksella pystyy luomaan useita varastoja, tarkastelemaan niiden tilavuuksia ja saldoja sekä lisäämään ja ottamaan tavaraa. Sovellus toimi selaimessa kokeillessani sitä. Toteutus vastasi GitHub-issueen kirjoitettuja vaatimuksia.

## 2. Miten varmistin, että ratkaisu toimii?

Käynnistin sovelluksen paikallisesti ja testasin sitä selaimessa. Loin Mehu-varaston, jonka tilavuus oli 20. Lisäsin varastoon 5 yksikköä tavaraa ja otin pois 2 yksikköä. Lopullinen saldo oli oikein 3. Loin myös toisen varaston nimeltä Maito, jonka tilavuus oli 50. Molemmat varastot näkyivät listassa oikein. Lisäksi tarkistin automaattisten testien tulokset ja GitHub Actions -työnkulun onnistumisen.

## 3. Tekikö agentti testit, ja olivatko ne hyviä?

Agentti teki Flask-käyttöliittymälle automatisoidut pytest-testit. Aluksi kaikki 21 testiä läpäisivät. GitHub-koodikatselmoinnissa pyysin lisäämään testit tilanteisiin, joissa käyttäjä yrittää lisätä varastoon liikaa tavaraa tai ottaa enemmän kuin varastossa on. Agentti lisäsi kaksi testiä. Tämän jälkeen kaikki 23 testiä läpäisivät. Pidin testejä hyödyllisinä, koska ne tarkistivat sekä tavallisia toimintoja että varaston kapasiteettiin ja saldoon liittyviä rajatilanteita.

## 4. Oliko koodi selkeää?

Käyttöliittymä käytti olemassa olevaa Varasto-luokkaa, joten varastojen toimintalogiikkaa ei tarvinnut toteuttaa uudelleen. Flask-sovelluksen koodi ja HTML-käyttöliittymä olivat erillisissä tiedostoissa. Lisäksi agentti korjasi toteutuksen aikana Pylintin ilmoittamia ongelmia. Lopullinen Pylint-tulos oli 10/10.

## 5. Opinko jotain uutta agentin tekemää koodia lukiessani?

Tehtävässä tutustuin siihen, miten Flaskilla voidaan toteuttaa yksinkertainen web-käyttöliittymä Python-sovellukselle. Näin myös, kuinka Flaskin testiasiakkaalla voidaan testata käyttäjän tekemiä toimintoja ilman selainta. Lisäksi opin, miten GitHubissa annettu katselmointipalaute voidaan toteuttaa uutena commitina samaan pull requestiin.
