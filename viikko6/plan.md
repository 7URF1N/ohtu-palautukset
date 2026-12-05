# Viikko 6

## Miltä agentin ensimmäinen suunnitelma näytti, ja mitä siihen muutettiin?
Käytin tehtävän toteuttamiseen OpenCodea sekä sen Plan- ja Build-agentteja. OpenCoden ensimmäisessä suunnitelmassa kyselykieli toteutettiin erilliseen `query_parser.py`-tiedostoon. Suunnitelma sisälsi tokenisoinnin, yksittäisten ehtojen käsittelyn, `and`- ja `or`-operaattorit, yksikkötestit sekä dokumentaation. Pyysin agenttia muuttamaan suunnitelmaa ennen toteutusta. Päivitettyyn suunnitelmaan lisättiin oikealla NHL-aineistolla tehtävät integraatiotestit, numeeristen ehtojen rajatapaustestit ja yksikkötestien erottaminen verkkoyhteyttä käyttävistä testeistä.

## Noudattiko agentti suunnitelmaa toteutusvaiheessa?

Agentti noudatti suunnitelmaa pääosin hyvin. Toteutus tehtiin pienissä vaiheissa. Ensin tokenisointi, sitten yksittäiset ehdot, `and`-operaattori ja lopuksi `or`-operaattori. Jokaisen vaiheen jälkeen suoritettiin testit ja tarkistettiin toteutusta ennen seuraavaan vaiheeseen siirtymistä. Yksikkötestejä kertyi 32 ja integraatiotestejä 2. Molemmat kurssin esimerkkikyselyt palauttivat odotetut pelaajat.

## Oliko agentin tuottama koodi ymmärrettävää ja rakenteeltaan selkeää?

Koodi on jaettu erillisiin toimintoihin, kuten `tokenize`, `_add_condition`, `_parse_and_group` ja `parse`. Tämä helpottaa eri vaiheiden ymmärtämistä. Toteutus hyödyntää aiemmissa tehtävissä tehtyä `QueryBuilder`-luokkaa. Erilliset yksikkötestit myös auttavat ymmärtämään ohjelman toimintaa.

## Opitko tehtävässä jotain uutta?

Tehtävässä harjoiteltiin tekoälyagentin ohjaamista vaiheittain sen sijaan, että koko toteutus olisi pyydetty yhdellä kertaa. Opin myös kyselykielen jäsentämisen periaatteita, erityisesti sen, miten merkkijono voidaan muuttaa tokeneiksi ja miten `and`- ja `or`-operaattorien etusijajärjestys voidaan toteuttaa.