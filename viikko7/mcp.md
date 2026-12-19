# Viikko 7 – Tehtävä 6
# 1. Miten Playwright MCP -palvelimen käyttö sujui, ja löysikö agentti selaimella ongelmia?

Playwright MCP toimi lopulta hyvin. Aluksi selain oli lukittuna, mutta sain ongelman korjattua --isolated-asetuksella. Agentti testasi kaikki kolme pelimuotoa ja löysi puuttuvan faviconin aiheuttaman 404-virheen. Enter-näppäimellä pelaaminen jäi vielä epävarmaksi.

# 2. Ottiko agentti skillsin käyttöön ilman erillistä pyyntöä? Miten kuvauksen sanamuoto vaikutti siihen?

Kyllä, agentti latasi ui-testaus-skillsin, vaikka en maininnut sen nimeä. Kuvaus auttoi agenttia tunnistamaan, että skillsi liittyy käyttöliittymän testaamiseen. Ensimmäisellä kerralla agentti käytti kuitenkin Seleniumia. Myöhemmin sain testauksen toimimaan myös Playwright MCP:llä.

# 3. Milloin käyttäisit skillsiä, milloin prompt-tiedostoa ja milloin ohjetiedostoa?

Käyttäisin skillsiä toistuvissa tehtävissä, kuten käyttöliittymän testaamisessa. Prompt-tiedostoa käyttäisin tietyn komennon suorittamiseen, esimerkiksi koodikatselmointiin. AGENTS.md-ohjetiedostoon kirjoittaisin projektin yleiset ohjeet, joita agentin pitää noudattaa.
