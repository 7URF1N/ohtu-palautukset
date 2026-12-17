# Viikko 7 – Tehtävä 5

# 1. Päätyikö agentti toimivaan ratkaisuun, ja miten varmistuit siitä?

Kyllä. Kokeilin web-käyttöliittymää itse ja ajoin Robot Framework -testit. Lopulta kaikki 6 testiä menivät läpi.

# 2. Kuinka paljon jouduit ohjaamaan agenttia matkan varrella?

Jouduin ohjaamaan agenttia jonkin verran ja tarkistamaan sen tekemiä muutoksia. Suurimman osan koodista agentti teki kuitenkin itse.

# 3. Kuinka hyviä agentin tekemät testit olivat?

Testit olivat pääosin hyviä, mutta eivät täydellisiä. Katselmoinnin jälkeen korjasin yhden testin pistetilanteen tarkistusta tarkemmaksi.

# 4. Onko agentin tekemä koodi ymmärrettävää, ja miten agentti muutti edellisessä tehtävässä tekemääsi koodia?

Koodi oli mielestäni ymmärrettävää. Agentti käytti aiempaa pelilogiikkaa ja lisäsi sen ympärille Flask-web-käyttöliittymän muuttamatta koko pelin rakennetta.

# 5. Oliko itse tehtävän muutoksen tekeminen helppoa?

Melko helppoa. Muutin pelin lopetusehtoa niin, että voittoon tarvitaan vähintään kolme voittoa ja kahden voiton ero.

# 6. Noudattiko agentti prompt-tiedoston ohjeita? Miten varmistit sen, ja pitikö prompt-tiedostoa muuttaa?

Kyllä. Tarkistin katselmointiraportista, että agentti oli käynyt läpi kaikki 16 lähdekoodi- ja testitiedostoa sekä käsitellyt vaaditut asiat. Komento saatiin toimimaan oikeassa projektikansiossa, eikä siihen tarvinnut tehdä suurempia muutoksia.

# 7. Mitä katselmointi löysi, ja olivatko löydökset aiheellisia?

Katselmointi löysi Robot Framework -testistä liian epätarkan pistetilanteen tarkistuksen. Korjasin sen, ja kaikki 6 testiä menivät läpi. Löydös oli mielestäni aiheellinen.

# 8. Mitä uutta opit?

Opin käyttämään OpenCodea, tekemään oman katselmointikomennon ja kirjoittamaan Robot Framework -testejä. Opin myös, että tekoälyn tekemät muutokset kannattaa aina tarkistaa itse.