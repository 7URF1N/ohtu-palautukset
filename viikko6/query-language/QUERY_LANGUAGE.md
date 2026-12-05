# NHL-pelaajien kyselykieli

Kyselykielen avulla muodostetaan ehtoja NHL-pelaajille tekstimuotoisesta kyselystä. `parse(query_string)` muuntaa kyselyn matcher-olioksi, jonka avulla esimerkiksi `Statistics.matches` palauttaa kyselyä vastaavat pelaajat.

## Käyttö

Projektin `src`-hakemiston moduulit voi ottaa käyttöön esimerkiksi lisäämällä hakemiston Pythonin moduulipolkuun. Alla oleva esimerkki näyttää kyselyn käytön yhdessä olemassa olevien `PlayerReader`- ja `Statistics`-luokkien kanssa:

```python
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from player_reader import PlayerReader
from query_parser import parse
from statistics import Statistics

url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
statistics = Statistics(PlayerReader(url))
matcher = parse("team = NYR and goals >= 10 and goals < 20")

for player in statistics.matches(matcher):
    print(player)
```

`parse` palauttaa matcher-olion; `Statistics.matches` huolehtii pelaajien suodattamisesta.

## Tuetut ehdot

| Kenttä | Merkitys | Tuetut operaattorit | Arvo |
| --- | --- | --- | --- |
| `team` | Pelaajan joukkue | `=` | Joukkueen tunniste, esimerkiksi `NYR` |
| `goals` | Maalien määrä | `>=`, `<` | Kokonaisluku |
| `assists` | Syöttöjen määrä | `>=`, `<` | Kokonaisluku |
| `points` | Pisteet, eli maalit ja syötöt yhteensä | `>=`, `<` | Kokonaisluku |

Esimerkkejä yksittäisistä ehdoista:

```text
team = NYR
goals >= 10
goals < 20
assists >= 10
points < 50
```

Vertailut ovat tarkkoja: esimerkiksi `goals >= 10` hyväksyy arvon 10 ja sitä suuremmat arvot, kun taas `goals < 20` ei hyväksy arvoa 20.

## Loogiset operaattorit ja etusijajärjestys

Ehtoja voi yhdistää avainsanoilla `and` ja `or`:

- `and` vaatii kaikkien samaan ryhmään kuuluvien ehtojen täyttymisen.
- `or` vaatii vähintään yhden OR-ryhmän täyttymisen.
- `and` sitoo vahvemmin kuin `or`: kyselyssä käsitellään ensin kaikki peräkkäiset `and`-ehdot ryhminä, ja nämä ryhmät yhdistetään `or`-operaattorilla.

Kyselykielen tämänhetkinen syntaksi ei tue sulkeita. Ryhmittely määräytyy operaattorien etusijasta.

## Syntaksi

Kieliopin yksinkertaistettu kuvaus:

```text
kysely       := and-ryhmä ("or" and-ryhmä)*
and-ryhmä    := ehto ("and" ehto)*
ehto         := joukkue-ehto | tilasto-ehto
joukkue-ehto := "team" "=" joukkue
tilasto-ehto := ("goals" | "assists" | "points") (">=" | "<") kokonaisluku
joukkue      := kirjain-tai-alaviiva (kirjain-tai-numero-tai-alaviiva)*
kokonaisluku := numero+
```

Esimerkit käyttävät pieniä `and`- ja `or`-avainsanoja. Ehtojen ja operaattorien välissä voi olla välilyöntejä; ylimääräiset välilyönnit käsitellään. Kyselyssä on oltava vähintään yksi ehto.

Esimerkiksi

```text
team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50
```

tulkitaan näin:

```text
(team = PHI AND assists >= 10 AND goals < 10)
OR
(team = EDM AND points >= 50)
```

## NHL-esimerkkikyselyt

Seuraavat kyselyt on testattu kauden 2024–2025 aineistolla osoitteesta `https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt`.

1. Kysely `team = NYR and goals >= 10 and goals < 20` palauttaa **3 pelaajaa**: Adam Fox, Alexis Lafrenière ja Jonny Brodzinski.
2. Kysely `team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50` palauttaa **9 pelaajaa**: Nick Seeler, Jamie Drysdale, Egor Zamula, Leon Draisaitl, Rasmus Ristolainen, Evan Bouchard, Travis Sanheim, Connor McDavid ja Cam York.

## Toteutuksen kulku

`tokenize(query_string)` lukee merkkijonon vasemmalta oikealle ja tuottaa kenttiä, joukkueita, kokonaislukuja, vertailuoperaattoreita sekä `and`- ja `or`-avainsanoja vastaavan token-listan. Tokenisointi tunnistaa `>=`-operaattorin yhtenä tokenina. Tuntematon merkki aiheuttaa `ValueError`-poikkeuksen.

`parse(query_string)` kutsuu tokenisointia, kokoaa ehdot `and`-ryhmiksi ja muodostaa jokaiselle ryhmälle oman `QueryBuilder`-olion. Ryhmien muodostaminen ennen niiden OR-yhdistämistä toteuttaa `and`-operaattorin vahvemman sitovuuden. Yksittäinen ryhmä palautetaan sen builderin `build()`-tuloksena. Useat ryhmät yhdistetään `QueryBuilder.one_of`-metodilla, ja tuloksena palautetaan valmis matcher `build()`-metodilla.

`QueryBuilder` puolestaan käyttää olemassa olevia matcher-luokkia: joukkue-ehdolle `plays_in`, vähintään-ehdolle `has_at_least` ja alle-ehdolle `has_fewer_than`. Ehtojen arviointilogiikka on matchereissa; parseri vastaa vain kyselytekstin tulkitsemisesta ja matcher-rakenteen kokoamisesta.

```mermaid
flowchart TD
    A["Kyselymerkkijono"] --> B["tokenize(query_string)"]
    B --> C["Token-lista"]
    C --> D["parse: tunnista ehdot ja and-ryhmät"]
    D --> E["Luo QueryBuilder jokaiselle ryhmälle"]
    E --> F{"Useita OR-ryhmiä?"}
    F -- "Kyllä" --> G["QueryBuilder.one_of(...)"]
    F -- "Ei" --> H["Ryhmän QueryBuilder"]
    G --> I["build()"]
    H --> I
    I --> J["Valmis Matcher-olio"]
```

### Operaattorien ryhmittely

Jokainen `and`-ryhmä muodostuu yhdestä tai useammasta ehdosta. `or` aloittaa seuraavan ryhmän. Lopuksi ryhmät yhdistetään OR-operaatiolla:

```mermaid
flowchart TD
    subgraph G1["AND-ryhmä 1"]
        direction LR
        A["team = PHI"] --> AND1["AND"] --> B["assists >= 10"] --> AND2["AND"] --> C["goals < 10"]
    end
    subgraph G2["AND-ryhmä 2"]
        direction LR
        D["team = EDM"] --> AND3["AND"] --> E["points >= 50"]
    end
    C --> OR["OR"]
    E --> OR
    OR --> R["Valmis kysely: ryhmä 1 TAI ryhmä 2"]
```

Kaavion tulkinta on `(team = PHI AND assists >= 10 AND goals < 10) OR (team = EDM AND points >= 50)`. Siten esimerkiksi PHI-pelaajan on täytettävä kaikki ensimmäisen ryhmän ehdot, kun taas EDM-pelaajan on täytettävä toisen ryhmän ehdot.

## Virheelliset kyselyt

Virheelliset kyselyt aiheuttavat `ValueError`-poikkeuksen. Virheilmoitus pyrkii kertomaan, mikä ehto tai rakenne on virheellinen. Poikkeus tulee esimerkiksi seuraavista:

- tyhjä kysely tai muu kuin merkkijonona annettu syöte;
- tuntematon kenttä tai kentälle tukematon operaattori;
- numeeriselle kentälle annettu ei-kokonaislukuarvo;
- puutteellinen ehto tai väärässä kohdassa oleva `and`/`or`;
- kyselyssä oleva tunnistamaton merkki.

Esimerkiksi `goals = 10`, `goals >=` ja `goals >= 10 or` ovat virheellisiä. Virheellinen kysely voidaan käsitellä kutsujassa tavallisella poikkeuskäsittelyllä:

```python
try:
    matcher = parse("goals = 10")
except ValueError as error:
    print(f"Virheellinen kysely: {error}")
```

## Testien suorittaminen

Testit suoritetaan projektin `viikko6/query-language`-juurihakemistosta. Yksikkötestit ja verkkoyhteyttä käyttävät integraatiotestit on erotettu tiedostonimien perusteella, joten ne voidaan ajaa itsenäisesti.

Yksikkötestit eivät vaadi verkkoyhteyttä:

```text
uv run python -m unittest discover -s tests -p "test_query_parser.py"
```

Integraatiotestit lataavat NHL-aineiston `PlayerReader`-luokalla ja vaativat verkkoyhteyden:

```text
uv run python -m unittest discover -s tests -p "test_query_parser_integration.py"
```
