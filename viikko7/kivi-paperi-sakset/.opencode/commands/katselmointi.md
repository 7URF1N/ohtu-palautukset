---
description: Katselmoi koko projektin koodin
agent: plan
---

Tee perusteellinen koodikatselmointi tälle Kivi–paperi–sakset-projektille.

TÄRKEÄT OHJEET:

1. Katselmoi KOKO projekti, ei vain viimeisimpiä Git-muutoksia.
2. Luettele ensin projektin kaikki lähdekoodi- ja testitiedostot ja lue jokainen niistä kokonaan. Tarkasta myös olennaiset projektin asetustiedostot.
3. Tarkasta Python-tiedostojen lisäksi JavaScript, HTML, CSS, Robot Framework -testit ja testien apukoodi.
4. Tee katselmointi ITSE. Älä delegoi sitä toiselle agentille tai alitehtävälle.
5. Älä muuta, lisää tai poista mitään tiedostoja. Älä korjaa löytämiäsi ongelmia automaattisesti.
6. Älä rajoita tarkastelua `git diff` -tulokseen.
7. Ohita vain generoitu sisältö, kuten .venv, __pycache__ ja test-results. Kerro, mitä ohitit.

Kirjoita katselmointiraportti suomeksi seuraavissa osioissa:

## 1. Suunnittelu ja koodin rakenne
Arvioi suunnitteluperiaatteita, vastuiden jakoa, riippuvuuksia, koodin toistoa sekä olemassa olevan pelilogiikan uudelleenkäyttöä.

## 2. Testien kattavuus ja laatu
Arvioi Python- ja Robot Framework -testejä, niiden luotettavuutta, mahdollisia puuttuvia testitapauksia ja testikoodin ylläpidettävyyttä.

## 3. Tietoturva
Tarkasta erityisesti debug=True-asetukset, kovakoodatut salaisuudet, käyttäjän syötteiden validointi, selainistunnot ja mahdolliset muut tietoturvariskit.

## 4. Löydökset ja korjausehdotukset
Ilmoita jokaisesta löydetystä ongelmasta:
- vakavuus
- tiedoston nimi ja rivinumero tai rivialue
- ongelman selitys
- konkreettinen korjausehdotus

Jos jostakin tarkastelun osa-alueesta ei löydy ongelmia, kerro se ja perustele havainto.

## 5. Katselmoidut tiedostot
Luettele raportin lopussa KAIKKI tarkastamasi tiedostot täydellisine suhteellisine polkuineen.
Varmista ennen raportin valmistumista, ettei yksikään projektin lähdekoodi- tai testitiedosto jäänyt tarkastamatta.
Älä tee Git-committia tai Git-pushia.
