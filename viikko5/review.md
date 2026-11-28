# Viikko 5 – Tehtävä 5: Koodikatselmoinnin raportti

## 1. Mitä huomioita agentti teki koodistani?

Käytin OpenCoden Plan-agenttia tennis-projektin refaktoroinnin katselmointiin. Agentti vertasi `tennis_refactoring`-haaran muutoksia `main`-haaraan. Agentti ei löytänyt varsinaisia virheitä. Agentti ehdotti kuitenkin, että `get_score()`-metodissa käytetty pisteiden nimilista siirrettäisiin luokan vakioksi, koska sama lista luotiin uudelleen jokaisella metodin kutsulla.

## 2. Olivatko ehdotetut muutokset hyviä?

Ehdotus oli mielestäni hyvä, vaikka se oli pieni parannus. Toteutin sen määrittelemällä luokkaan vakion:

`POINT_NAMES = ("Love", "Fifteen", "Thirty", "Forty")`

Muutin `get_score()`-metodin käyttämään tätä vakiota. Näin pisteiden nimet määritellään yhdessä paikassa ja koodi on hieman selkeämpää.
Suoritin muutoksen jälkeen testit komennolla `uv run pytest`, ja kaikki testit menivät läpi.

## 3. Kuinka hyödylliseksi koit agentin tekemän katselmoinnin?

Katselmointi oli hyödyllinen, koska sain ulkopuolisen arvion omista koodimuutoksistani. Agentti tarkasteli koodin luettavuutta, ylläpidettävyyttä ja mahdollisia virheitä. Katselmointi auttoi myös ymmärtämään, että refaktoroinnissa pienetkin parannukset voivat tehdä koodista selkeämpää.

## 4. Huomasiko agentti jotain, minkä olisit itse jättänyt huomaamatta? Entä jäikö siltä jotain oleellista huomaamatta?

Agentti huomasi pisteiden nimilistan toistuvan luomisen. En ollut itse kiinnittänyt siihen erityistä huomiota. Agentti ei suorittanut testejä, vaan tarkasteli testitiedoston sisältöä. En havainnut katselmoinnissa muita selvästi olennaisia puutteita.

## 5. Miltä agentin kommentit tuntuivat verrattuna siihen, että saman palautteen olisi antanut tiimikaveri? Mitä palautteen antamisessa kannattaa ottaa huomioon, kun katselmoijana on ihminen?

Agentin palaute oli selkeää ja teknistä. Se kertoi, missä ongelma sijaitsi, miksi asiaa voisi parantaa ja miten korjaus voitaisiin toteuttaa. Tekoälyn palaute oli hyödyllistä, mutta sitä ei kannata hyväksyä automaattisesti. Ehdotukset pitää arvioida itse ja muutosten toimivuus varmistaa testeillä.

## Yhteenveto

OpenCoden katselmoinnissa ei löytynyt varsinaisia virheitä, mutta agentti ehdotti yhtä pientä parannusta. Toteutin ehdotuksen, testasin muutoksen ja päivitin pull requestin. Lopuksi yhdistin pull requestin `main`-haaraan GitHubissa.